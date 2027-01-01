# Cliente de teste

- Pack a
- Resultado: FALHA (skipped)
- Arquivos .jar na pasta mods: 0. Mods de cliente esperados no teste: 31
- Fotos de tela: 0 fotos, 0 diferentes, 0 no relatório. Ficam em telas/, ao lado deste relatório
- Sem latest.log. O jogo não chegou a abrir.

## Fim da instalação do pack

```
There was an error downloading packwiz-installer:
java.io.IOException: Server returned HTTP response code: 403 for URL: https://api.github.com/repos/comp500/packwiz-installer/releases/latest
	at java.base/sun.net.www.protocol.http.HttpURLConnection.getInputStream0(HttpURLConnection.java:2034)
	at java.base/sun.net.www.protocol.http.HttpURLConnection.getInputStream(HttpURLConnection.java:1632)
	at java.base/sun.net.www.protocol.https.HttpsURLConnectionImpl.getInputStream(HttpsURLConnectionImpl.java:223)
	at link.infra.packwiz.installer.bootstrap.Main.requestRelease(Main.java:352)
	at link.infra.packwiz.installer.bootstrap.Main.doUpdate(Main.java:100)
	at link.infra.packwiz.installer.bootstrap.Main.<init>(Main.java:85)
	at link.infra.packwiz.installer.bootstrap.Main.main(Main.java:46)
There was an error loading packwiz-installer (did it download properly?):
java.lang.ClassNotFoundException: link.infra.packwiz.installer.Main
	at java.base/java.net.URLClassLoader.findClass(URLClassLoader.java:445)
	at java.base/java.lang.ClassLoader.loadClass(ClassLoader.java:593)
	at java.base/java.lang.ClassLoader.loadClass(ClassLoader.java:526)
	at java.base/java.lang.Class.forName0(Native Method)
	at java.base/java.lang.Class.forName(Class.java:536)
	at java.base/java.lang.Class.forName(Class.java:515)
	at link.infra.packwiz.installer.bootstrap.LoadJAR.loadClass(LoadJAR.java:30)
	at link.infra.packwiz.installer.bootstrap.LoadJAR.start(LoadJAR.java:48)
	at link.infra.packwiz.installer.bootstrap.Main.<init>(Main.java:91)
	at link.infra.packwiz.installer.bootstrap.Main.main(Main.java:46)
```
