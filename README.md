# Nazmus · Visual Product Search

Find catalog items from a reference photo. The same search is available through a browser and a JSON API, so you can compare matches visually before integrating the service into another application.

## How a search works

The Flask app sends the query image to TensorFlow Serving. The model produces a compact representation that Elasticsearch compares with indexed images. The import tools set up a neighbor index and a Hamming-distance function. A close visual match is a candidate for review, not a verified product ID.

## Start with a small catalog

Use Docker with Compose, Bash, `wget` and `unzip`. Keep the development services on a trusted machine. The Compose file publishes Elasticsearch on port 9200.

```bash
git clone https://github.com/Mouniraithammadi/Nazmus.git
cd Nazmus/dh
mkdir -p images
bash get_model.sh
```

Copy a few distinct images into `dh/images/`. In [docker-compose.yaml](dh/docker-compose.yaml), replace the machine-specific catalog directory mounted by `app` with this entry under its existing `volumes` list. Keep the tools mount.

```yaml
- ./images:/app/static/images/
```

From `dh/`, start the services and check that Elasticsearch responds.

```bash
docker compose up -d --build
docker compose ps
curl -fsS http://localhost:9200/
```

Once the model and Elasticsearch are ready, run `docker exec dh_app /tools/import_dir.sh`. This initializes the search index and imports the mounted images. Open [the search page](http://localhost/) and try one of the original images.

## Query the API

With `query.jpg` in the current directory, send a multipart request.

```bash
curl -sS http://localhost/api \
  -F 'useURL=0' -F 'url=' -F 'maxResults=5' \
  -F 'upload=@query.jpg'
```

Inspect `images` for ranked matches and `error` for a failed request. The handler expects the `url` field even for a local upload. [api_test.py](api_test.py) shows the Python client. Nginx forwards requests on port 80 to the app.

## Preparing a larger dataset

[download.py](download.py) reads the `url` and `type` fields in [images.csv](images.csv) and prepares images in `dh/images/`. For the alternative Kaggle source, review the dataset and destination in [dataset.py](dataset.py), install the Kaggle client and configure credentials outside Git before running the script.

For the Python preparation tools, run `python -m pip install -r requirements.txt` from the repository root in a virtual environment. If you already have an image archive, extract it into the mounted directory instead of downloading the images again.

## Troubleshooting

- **No results** — Run `docker exec dh_app ls /app/static/images` and compare the filenames with your local folder. Check the import output.
- **Model unavailable** — Check `docker compose logs tf-serving` and the model directory created by [get_model.sh](dh/get_model.sh).
- **Elasticsearch fails to start** — Check its logs and the permissions of the configured data directory before changing ownership.

See the [ElasticHash slides](ElasticHash_slides.pdf) for background and the [experiment notes](experiments/README.md) for further evaluation.

---

**Topics** · [image-search](https://github.com/topics/image-search) · [elasticsearch](https://github.com/topics/elasticsearch) · [tensorflow-serving](https://github.com/topics/tensorflow-serving) · [docker-compose](https://github.com/topics/docker-compose) · [flask](https://github.com/topics/flask) · [computer-vision](https://github.com/topics/computer-vision)
