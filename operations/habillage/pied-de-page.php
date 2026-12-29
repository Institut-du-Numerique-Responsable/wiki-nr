# ---- LIENS DE PIED DE PAGE VERS L ECOSYSTEME ----
# Presents sur toutes les pages des cinq wikis, via le pied de page du skin.
# /images/inr/wiki-inr.css affiche ces quatre liens sous forme de logos.
$wgHooks['SkinAddFooterLinks'][] = function ( $skin, $key, &$footerLinks ) {
	if ( $key !== 'places' ) {
		return true;
	}
	$lang = $skin->getLanguage()->getCode();
	$libelles = [
		'fr' => [ 'Institut du Numérique Responsable', 'Portail ISIT Europe', 'ISIT Belgique', 'ISIT Suisse' ],
		'en' => [ 'Institute for Sustainable IT', 'ISIT Europe portal', 'ISIT Belgium', 'ISIT Switzerland' ],
		'de' => [ 'Institut für verantwortungsvolle Digitalisierung', 'ISIT-Europa-Portal', 'ISIT Belgien', 'ISIT Schweiz' ],
		'nl' => [ 'Instituut voor Duurzame IT', 'ISIT Europa-portaal', 'ISIT België', 'ISIT Zwitserland' ],
		'es' => [ 'Instituto de TI Responsable', 'Portal ISIT Europa', 'ISIT Bélgica', 'ISIT Suiza' ],
	];
	$l = $libelles[$lang] ?? $libelles['en'];
	$cibles = [
		'https://institutnr.org',
		'https://isit-europe.org',
		'https://isit-be.org',
		'https://isit-ch.org',
	];
	foreach ( $cibles as $i => $url ) {
		$footerLinks['inr-' . $i] = Html::element( 'a', [ 'href' => $url ], $l[$i] );
	}
	# Pages légales : une version par wiki, dans l'espace Custom. La langue est celle du wiki,
	# pas celle de l'interface : le titre d'une page dépend du wiki où elle se trouve.
	$legales = [
		'fr' => [ [ 'Custom:Mentions_légales', 'Mentions légales' ], [ "Custom:Déclaration_d'accessibilité", 'Accessibilité : non conforme' ], [ 'Custom:Écoconception', 'Écoconception' ] ],
		'en' => [ [ 'Custom:Legal_notice', 'Legal notice' ], [ 'Custom:Accessibility_statement', 'Accessibility: non-compliant' ], [ 'Custom:Ecodesign', 'Ecodesign' ] ],
		'de' => [ [ 'Custom:Impressum', 'Impressum' ], [ 'Custom:Erklärung_zur_Barrierefreiheit', 'Barrierefreiheit: nicht konform' ], [ 'Custom:Ökodesign', 'Ökodesign' ] ],
		'nl' => [ [ 'Custom:Juridische_kennisgeving', 'Juridische kennisgeving' ], [ 'Custom:Toegankelijkheidsverklaring', 'Toegankelijkheid: voldoet niet' ], [ 'Custom:Ecodesign', 'Ecodesign' ] ],
		'es' => [ [ 'Custom:Aviso_legal', 'Aviso legal' ], [ 'Custom:Declaración_de_accesibilidad', 'Accesibilidad: no conforme' ], [ 'Custom:Ecodiseño', 'Ecodiseño' ] ],
	];
	global $wgLanguageCode;
	foreach ( $legales[$wgLanguageCode] ?? [] as $n => $p ) {
		$footerLinks['nr-' . [ 'legal', 'accessibilite', 'ecoconception' ][$n]] = Html::element( 'a', [ 'href' => '/nr/' . wfUrlencode( $p[0] ) ], $p[1] );
	}
	return true;
};

# Habillage INR du 29/12/2026 : police, couleurs, drapeaux et pied de page, pour les cinq wikis.
# Fichiers dans /applis/wiki/data/fs/images/inr/, hors du dossier remplacé à chaque mise à jour.
$wgHooks['BeforePageDisplay'][] = static function ( $out ) {
	$out->addStyle( '/images/inr/wiki-inr.css?v=20261229b' );
	# Lien d'évitement : Timeless n'en fournit pas.
	$t = [ 'fr' => 'Aller au contenu', 'en' => 'Skip to content', 'de' => 'Zum Inhalt springen', 'nl' => 'Naar de inhoud', 'es' => 'Ir al contenido' ];
	$l = $t[$out->getLanguage()->getCode()] ?? $t['en'];
	$out->addHeadItem( 'nr-evitement', '<script>document.addEventListener("DOMContentLoaded",function(){var a=document.createElement("a");a.className="nr-evitement";a.href="#mw-content";a.textContent='
		. json_encode( $l, JSON_HEX_TAG | JSON_HEX_AMP ) . ';document.body.prepend(a)})</script>' );
};

# Licences affichées en clair dans le pied de page, à la place des deux badges.
$nrLicences = [
	'fr' => [ [ 'Contenus du domaine public', 'Licence Creative Commons Zero 1.0' ], [ 'Propulsé par MediaWiki', 'Logiciel libre, licence GNU GPL v2 ou ultérieure' ], [ 'Police Source Sans 3', 'Licence SIL Open Font 1.1' ] ],
	'en' => [ [ 'Public domain content', 'Creative Commons Zero 1.0 licence' ], [ 'Powered by MediaWiki', 'Free software, GNU GPL v2 or later' ], [ 'Source Sans 3 typeface', 'SIL Open Font License 1.1' ] ],
	'de' => [ [ 'Gemeinfreie Inhalte', 'Lizenz Creative Commons Zero 1.0' ], [ 'Betrieben mit MediaWiki', 'Freie Software, GNU GPL v2 oder später' ], [ 'Schrift Source Sans 3', 'SIL Open Font License 1.1' ] ],
	'nl' => [ [ 'Inhoud in het publieke domein', 'Licentie Creative Commons Zero 1.0' ], [ 'Mogelijk gemaakt door MediaWiki', 'Vrije software, GNU GPL v2 of later' ], [ 'Lettertype Source Sans 3', 'SIL Open Font License 1.1' ] ],
	'es' => [ [ 'Contenidos de dominio público', 'Licencia Creative Commons Zero 1.0' ], [ 'Funciona con MediaWiki', 'Software libre, GNU GPL v2 o posterior' ], [ 'Tipografía Source Sans 3', 'Licencia SIL Open Font 1.1' ] ],
];
$nrL = $nrLicences[$lang ?? 'en'] ?? $nrLicences['en'];
$nrBloc = static function ( $url, $img, $t ) {
	return '<a class="nr-licence" href="' . htmlspecialchars( $url ) . '">' . $img
		. '<span><b>' . htmlspecialchars( $t[0] ) . '</b>' . htmlspecialchars( $t[1] ) . '</span></a>';
};
$wgFooterIcons = [
	'copyright' => [ 'copyright' => $nrBloc( 'https://creativecommons.org/publicdomain/zero/1.0/',
		'<img src="/images/inr/cc-0.webp" alt="" width="88" height="31" loading="lazy">', $nrL[0] ) ],
	'poweredby' => [ 'mediawiki' => $nrBloc( 'https://www.mediawiki.org/',
		'<img src="/images/inr/mediawiki-32.webp" srcset="/images/inr/mediawiki-64.webp 2x" alt="" width="32" height="32" loading="lazy">', $nrL[1] ) ],
	'police' => [ 'ofl' => $nrBloc( 'https://openfontlicense.org/', '', $nrL[2] ) ],
];
unset( $nrLicences, $nrL, $nrBloc );
# ---- fin LIENS DE PIED DE PAGE ----
