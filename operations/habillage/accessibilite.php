# Bloc placé à la fin de LocalSettings.php sur rise.
# ---- ACCESSIBILITE INR, 29/12/2026 ----
# RGAA 13.2 : aucun lien n'ouvre un nouvel onglet sans prévenir. Tous s'ouvrent dans l'onglet courant.
$wgExternalLinkTarget = false;
$wgHooks['SidebarBeforeOutput'][] = static function ( $skin, &$sidebar ) {
	foreach ( $sidebar as &$liens ) {
		if ( is_array( $liens ) ) {
			foreach ( $liens as &$lien ) {
				if ( is_array( $lien ) ) {
					unset( $lien['target'] );
				}
			}
		}
	}
};
# ---- fin ACCESSIBILITE INR ----
