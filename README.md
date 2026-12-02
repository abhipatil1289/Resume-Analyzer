# AI Resume Analyzer

## Deploy to Render with Docker

This app needs a Groq API key and a reachable MySQL database. Render does not
provide a managed MySQL service, so provision MySQL with a provider that allows
connections from your Render service.

1. Create the MySQL database and run [`schema.sql`](./schema.sql) against it.
2. Push this project to a Git repository.
3. In Render, create a **Blueprint** from that repository. Render will use
   [`render.yaml`](./render.yaml) to build the Docker image and create the web
   service.
4. Enter these environment variables when prompted:
   - `GROQ_API_KEY`: your Groq API key
   - `DB_HOST`: the MySQL server hostname (not `localhost`)
   - `DB_USER`: a MySQL user with insert access to the database
   - `DB_PASSWORD`: that user's password
   - `DB_NAME`: the database containing the `resume_analysis` table
5. Deploy the service and open its Render URL.

Keep secrets in Render's environment settings. The Docker build excludes the
local `.env` file.

## Local Docker run

Build the image with `docker build -t resume-analyzer .`, then run it with the
same five environment variables configured for Render. For local MySQL, use
`host.docker.internal` as `DB_HOST` rather than `localhost`.
