## Install


`pip install elastichash`

## Custom image dataset

You can use the system to perform image similarity search on a custom natural image dataset. However, for reasonable 
results, this requires a directory with enough images to index.

* Go to app directory `cd dh`
* Download model and unpack `./get_model.sh`
* copy the images to this dirctory of the images `ELASTIC/dh/images/`
* Start containers `docker-compose up -d`
* Wait until you see a json text in this url [localhost:9200](http://localhost:9200) or use the machine adress IP with `:9200` 
* If the elasticsearch container won't start its probably a permissions issue: `sudo chown 1000:1000 -R dh/elasticsearch/data/`
* run `docker exec dh_app /tools/import_dir.sh`
* For simple search go to [localhost](http://localhost)
* For using the API use `http://localhost/api` see the file `api_test.py`  for more details of usign the api 

