cd ~/Documents/coding/fastapiDeep/project/textcasepro
uv init
mkdir  -p app/db
mkdir app/account
mv main.py app/
cd app/

touch __init__.py db/__init__.py account/__init__.py 
touch db/config.py  account/models.py account/services.py
