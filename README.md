### Quick Start

#### You'll need a running postgres server and uv installed

`git clone git@github.com:toxypiks/no_bs_backend_example.git`<br>
`cd no_bs_backend_example`<br>
`uv venv env`<br>
`source env/bin/activate`<br>
`uv python install 3.12`<br>
`uv pip install requirements`<br>
`cd webserver`<br>
`python main.py`

#### How to set up postgres

* Install postgres

`sudo pacman -S postgresql`<br>

* Initialize database

`sudo -iu postgres initdb --locale $LANG -E UTF8 -D /var/lib/postgres/data`<br>

* Start service

`sudo systemctl start postgresql`<br>

* Log in as posgres user

`sudo -iu postgres psql`<br>

* Create user

`CREATE USER no_bs_user WITH PASSWORD '1234';`<br>

* Create database and grant all privileges to user

`CREATE DATABASE no_bs;`<br>
`GRANT ALL PRIVILEGES ON DATABASE no_bs TO no_bs_user;`

* Logout of postgres shell

`\q`

* Connect to database as user

`psql -U no_bs_user -d no_bs`<br>
