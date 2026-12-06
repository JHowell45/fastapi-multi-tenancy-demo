ARG PYTHON_VERSION="3.13"
ARG UV_VERSION="0.13.5"

FROM ghcr.io/astral-sh/uv:${UV_VERSION} AS uv
FROM python:${PYTHON_VERSION}


#########################################################
# Install uv                                            #
#########################################################
# Ref: https://docs.astral.sh/uv/guides/integration/docker/#installing-uv
COPY --from=uv /uv /uvx /bin/


#########################################################
# Set working directory                                 #
#########################################################
WORKDIR /api

#########################################################
# Optimisations                                         #
#########################################################
ENV PYTHONBUFFERED=1
# Compile bytecode
# Ref: https://docs.astral.sh/uv/guides/integration/docker/#compiling-bytecode
ENV UV_COMPILE_BYTECODE=1
# uv Cache
# Ref: https://docs.astral.sh/uv/guides/integration/docker/#caching
ENV UV_LINK_MODE=copy
ENV PYTHONPATH=/app
# Place executables in the environment at the front of the path
# Ref: https://docs.astral.sh/uv/guides/integration/docker/#using-the-environment
ENV PATH="/app/.venv/bin:$PATH"

#########################################################
# Install dependencies                                  #
#########################################################
# Ref: https://docs.astral.sh/uv/guides/integration/docker/#intermediate-layers
RUN --mount=type=cache,target=/root/.cache/uv \
    --mount=type=bind,source=uv.lock,target=uv.lock \
    --mount=type=bind,source=pyproject.toml,target=pyproject.toml \
    uv sync --frozen --no-install-project

#########################################################
# Copy package and migration configs                    #
#########################################################
COPY ./pyproject.toml ./uv.lock ./alembic.ini /api/

#########################################################
# Create and copy relevant directories                  #
#########################################################
RUN mkdir /logs
COPY ./migrations /api/migrations
COPY ./app /api/app

#########################################################
# Sync project                                          #
#########################################################
# Ref: https://docs.astral.sh/uv/guides/integration/docker/#intermediate-layers
RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync --group dev

CMD ["python", "/api/app/main.py"]
