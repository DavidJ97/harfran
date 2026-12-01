// Seuls les composants Ionic utilisés par Pandao, regroupés en un fichier (npm run build-ionic)
import { initialize } from '@ionic/core/components';
import { defineCustomElement as app } from '@ionic/core/components/ion-app.js';
import { defineCustomElement as header } from '@ionic/core/components/ion-header.js';
import { defineCustomElement as toolbar } from '@ionic/core/components/ion-toolbar.js';
import { defineCustomElement as title } from '@ionic/core/components/ion-title.js';
import { defineCustomElement as buttons } from '@ionic/core/components/ion-buttons.js';
import { defineCustomElement as content } from '@ionic/core/components/ion-content.js';
import { defineCustomElement as footer } from '@ionic/core/components/ion-footer.js';
import { defineCustomElement as tabBar } from '@ionic/core/components/ion-tab-bar.js';
import { defineCustomElement as tabButton } from '@ionic/core/components/ion-tab-button.js';
import { defineCustomElement as label } from '@ionic/core/components/ion-label.js';
import { defineCustomElement as badge } from '@ionic/core/components/ion-badge.js';
import { defineCustomElement as button } from '@ionic/core/components/ion-button.js';
initialize();
[app, header, toolbar, title, buttons, content, footer, tabBar, tabButton, label, badge, button].forEach(d => d());
