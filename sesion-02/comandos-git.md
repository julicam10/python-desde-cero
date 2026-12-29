# Comandos aprendidos de Git

## Empezar un proyecto
- `git init`: inicia Git en la carpeta donde se ejecuta el comando.
- `git clone <url>`: descarga un repositorio de GitHub a mi computador, ya conectado con él.
- `git config --global user.name "<nombre>"`: define el nombre que firma mis commits (igual con `user.email`).

## Revisar el estado
- `git status`: muestra en qué estado están mis archivos (modificados, preparados o sin seguimiento).
- `git diff`: muestra las diferencias entre el último commit y los cambios que aún no he preparado.
- `git log --oneline`: muestra el historial de commits, uno por línea, y hasta dónde llega GitHub (`origin/main`).

## Guardar cambios
- `git add <archivo>`: prepara un archivo para el próximo commit (`git add .` prepara todos).
- `git commit -m "<mensaje>"`: toma la foto de lo preparado y la guarda en mi computador. El mensaje empieza con un verbo en presente.
- `git restore <archivo>`: devuelve el archivo a como quedó en el último commit. Lo que no estaba guardado se pierde.
- `git rm --cached <archivo>`: deja de seguir un archivo en Git sin borrarlo de mi computador.

## Sincronizar con GitHub
- `git push`: sube mis commits a GitHub.
- `git push -u origin <rama>`: sube una rama nueva y la deja conectada con GitHub. Después basta con `git push`.
- `git pull`: baja a mi computador los commits que hay en GitHub y yo no tengo.

## Trabajar con ramas
- `git switch -c <rama>`: crea una rama nueva y se mueve a ella.
- `git switch <rama>`: se mueve a una rama que ya existe.
- `git branch`: muestra mis ramas; el `*` marca en la que estoy.
- `git branch -a`: muestra también las ramas que hay en GitHub.
- `git branch -d <rama>`: borra una rama de mi computador si ya se unió a `main`.
- `git push origin --delete <rama>`: borra una rama en GitHub.

## Flujo con pull request
1. `git switch -c <rama>` y hago mis cambios.
2. `git add` y `git commit`.
3. `git push -u origin <rama>`.
4. En GitHub: Create pull request, reviso Files changed y hago Merge.
5. `git switch main` y `git pull`.
6. Borro la rama con `git branch -d` y `git push origin --delete`.

## Archivo .gitignore
- Lista los archivos que Git debe ignorar, como `.env`, `__pycache__/` y `.DS_Store`.