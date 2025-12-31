# {{ TENANT_NAME }} Data Pipeline

This repository contains the data pipeline configuration for your Scy-Data workspace.

## Structure

```
├── databricks.yml          # DAB bundle configuration
├── src/
│   ├── notebooks/          # Databricks notebooks
│   ├── jobs/               # Job definitions
│   └── pipelines/          # DLT pipeline definitions
├── tests/                  # Unit tests
└── config/                 # Environment-specific configs
    ├── dev.yml
    └── prod.yml
```

## Getting Started

### Prerequisites

- [Databricks CLI](https://docs.databricks.com/dev-tools/cli/index.html) installed
- Access to your Databricks workspace
- Python 3.10+

### Setup

1. Configure Databricks CLI:
   ```bash
   databricks configure
   ```

2. Validate the bundle:
   ```bash
   databricks bundle validate
   ```

3. Deploy to development:
   ```bash
   databricks bundle deploy -t dev
   ```

## Deployment

### Development
```bash
databricks bundle deploy -t dev
databricks bundle run -t dev <job_name>
```

### Production
```bash
databricks bundle deploy -t prod
databricks bundle run -t prod <job_name>
```

## Resources

- [Databricks Asset Bundles](https://docs.databricks.com/dev-tools/bundles/index.html)
- [DLT Pipelines](https://docs.databricks.com/delta-live-tables/index.html)
- [Scy-Data Documentation](https://docs.scy-data.com)
