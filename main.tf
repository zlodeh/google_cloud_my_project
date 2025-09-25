terraform {
  required_providers {
    google = {
      source  = "hashicorp/google"
      version = "~> 5.0"
    }
  }
}

provider "google" {
  project = "my-project-1-473218"
  region  = "us-central1"
  zone    = "us-central1-a"
}
