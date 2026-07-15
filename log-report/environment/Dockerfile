# python:3.12-slim-bookworm, pinned by digest for a reproducible build.
# (Re-resolve this digest periodically if you intentionally want newer patches;
# base-image digests for "slim-bookworm" are rebuilt from time to time for
# security fixes, so pin-and-refresh rather than tracking a mutable tag.)
FROM python:3.12-slim-bookworm@sha256:8a7e7cc04fd3e2bd787f7f24e22d5d119aa590d429b50c95dfe12b3abe52f48b

RUN pip install --no-cache-dir pytest==8.4.1 pytest-json-ctrf==0.3.5

WORKDIR /app

COPY access.log /app/access.log
