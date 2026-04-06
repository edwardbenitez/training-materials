# Terraform Datalake Config Generator

Scans a folder for `*.container.yaml` files and generates a unified `datalake.yaml` output file listing all container names.

## Variables

| Name | Type | Description |
|------|------|-------------|
| `apps` | `string` | Path to the folder containing `.container.yaml` files |
| `datalake_name` | `string` | Name of the datalake written into the output file |

## Input file format (`*.container.yaml`)

```yaml
app-name: "my-app"
container-name: "my-app"
type: "application"
```

## Output (`datalake.yaml`)

```yaml
datalake: my-datalake
containers:
  - my-app1
  - my-app2
```

## Usage

```bash
# Copy and fill in the example vars file
cp terraform.tfvars.example terraform.tfvars

# Edit terraform.tfvars with your values:
# apps          = "./path/to/your/apps(tf-factories/apps)"
# datalake_name = "your-datalake-name"

terraform init
terraform apply
```

The generated `datalake.yaml` will appear in the module root after `apply`.

## Project structure

```
.
├── main.tf                     # Core logic: file discovery, parsing, output
├── variables.tf                # Input variable definitions
├── outputs.tf                  # Terraform outputs
├── versions.tf                 # Provider requirements
├── terraform.tfvars.example    # Example variable values
└── examples/
    └── apps/
        ├── my-app1.container.yaml
        └── my-app2.container.yaml
```
