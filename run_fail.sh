#!/bin/bash
cp Dockerfile Dockerfile.active
cp requirements.txt requirements.active
git add Dockerfile.active requirements.active
git commit -m "Trigger FAIL build"
git push
