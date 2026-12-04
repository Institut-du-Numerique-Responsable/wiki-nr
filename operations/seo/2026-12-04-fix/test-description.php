<?php
// Exercise the real provider with the installed Remex dependency.
class Config {
    public function get( $key ) { return ['table', 'script', 'style']; }
}
require '/applis/wiki/www/vendor/autoload.php';
require '/applis/wiki/www/extensions/Description2/includes/DescriptionProvider.php';
require $argv[1];
$provider = new MediaWiki\Extension\Description2\RemexDescriptionProvider( new Config() );
$cases = [
    ['<p>Texte&nbsp;: français &amp; numérique.</p>', "Texte\u{00a0}: français & numérique."],
    ['<p>Une &quot;citation&quot; et &#233;.</p>', 'Une "citation" et é.'],
    ['<p>Du <b>texte</b> simple.</p>', 'Du texte simple.'],
    ['<p>&lt;script&gt; reste du texte.</p>', '<script> reste du texte.'],
];
foreach ( $cases as [$html, $expected] ) {
    $actual = $provider->derive( $html );
    if ( $actual !== $expected ) {
        fwrite(STDERR, 'FAIL: ' . json_encode([$expected, $actual], JSON_UNESCAPED_UNICODE) . "\n");
        exit(1);
    }
}
echo "PASS: four real-provider extraction cases\n";
