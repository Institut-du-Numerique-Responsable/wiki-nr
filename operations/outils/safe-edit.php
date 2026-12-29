<?php
// Commande de maintenance MediaWiki, protégée contre les modifications concurrentes.
use MediaWiki\CommentStore\CommentStoreComment;
use MediaWiki\Content\ContentHandler;
use MediaWiki\Revision\SlotRecord;
use MediaWiki\Title\Title;
use MediaWiki\User\User;
require_once '/applis/wiki/www/maintenance/Maintenance.php';
class WikiNrSafeEdit extends Maintenance {
    public function __construct() {
        parent::__construct();
        $this->addOption('base', 'Expected current revision, or zero for a new page', true, true);
        $this->addOption('resume', 'Edit summary', true, true);
        $this->addOption('dry-run', 'Check revision without writing', false, false);
        $this->addArg('title', 'Exact page title');
    }
    public function execute() {
        $base = $this->getOption('base');
        if (!ctype_digit((string)$base)) { $this->fatalError('Invalid base revision'); }
        $title = Title::newFromText($this->getArg(0));
        // Articles et pages du projet (« Custom: » : mentions légales, confidentialité). Tout autre espace est refusé.
        if (!$title || !in_array($title->getNamespace(), [NS_MAIN, NS_PROJECT], true)) { $this->fatalError('Invalid article title'); }
        $user = User::newSystemUser(User::MAINTENANCE_SCRIPT_USER, ['steal' => true]);
        $page = $this->getServiceContainer()->getWikiPageFactory()->newFromTitle($title);
        $updater = $page->newPageUpdater($user);
        // Fixe la révision attendue ; saveRevision refuse aussi une modification survenue ensuite.
        if ($updater->hasEditConflict((int)$base)) { $this->fatalError('Revision conflict; no page was changed'); }
        if ($this->hasOption('dry-run')) { $this->output("Revision check OK\n"); return true; }
        $text = $this->getStdin(Maintenance::STDIN_ALL);
        if (trim($text) === '') { $this->fatalError('Empty content refused'); }
        $updater->setContent(SlotRecord::MAIN, ContentHandler::makeContent($text, $title));
        $updater->saveRevision(
            CommentStoreComment::newUnsavedComment($this->getOption('resume')),
            (int)$base === 0 ? EDIT_NEW : EDIT_UPDATE
        );
        if (!$updater->getStatus()->isOK()) { $this->fatalError((string)$updater->getStatus()); }
        $this->output("Saved with revision conflict protection\n");
        return true;
    }
}
$maintClass = WikiNrSafeEdit::class;
require_once RUN_MAINTENANCE_IF_MAIN;
