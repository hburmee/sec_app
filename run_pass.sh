#!/bin/bash
cp Dockerfile.fixed Dockerfile.active
cp requirements.fixed.txt requirements.active
git add Dockerfile.active requirements.active
git commit -m "Trigger PASS build"
git push
