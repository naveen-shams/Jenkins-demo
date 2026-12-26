# Jenkins pipeline demo

A Jenkins pipeline that builds a small Flask app into a Docker image, tests that same image, and runs it.

```
push  →  build image  →  test inside the image  →  replace the running container
```

If a test fails, the old container keeps running.

## Run it with Jenkins

1. Install Docker on the Jenkins server, and let the `jenkins` user use it.
2. In Jenkins, choose **New Item > Pipeline**.
3. Under **Pipeline**, choose **Pipeline script from SCM**, then **Git**, and enter `https://github.com/naveen-shams/Jenkins-demo.git` with the branch `main`.
4. Choose **Build Now**. The app is then on port 5000 of the server.

## Run it without Jenkins

```bash
docker build -t devops-app .
docker run --rm devops-app python -m unittest -v
docker run --rm -p 5000:5000 devops-app
```

## Licence

[MIT](LICENSE)
