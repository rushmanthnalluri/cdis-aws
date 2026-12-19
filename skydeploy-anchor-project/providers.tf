terraform {
  backend "s3" {}
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

variable "region" {
  default = "us-east-1"
}

locals {
  tags = { Project = "SkyDeploy", Course = "25CS2206E" }
}

provider "aws" {
  region = var.region
}
