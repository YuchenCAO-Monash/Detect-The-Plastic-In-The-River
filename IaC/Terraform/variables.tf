variable "project_id" {
  type = string
}

variable "region" {
  type    = string
  default = "asia-southeast1"
}

variable "zone" {
  type    = string
  default = "asia-southeast1-a"
}

variable "admin_username" {
  type    = string
  default = "yuchen"
}

variable "ssh_public_key_path" {
  type    = string
  default = "~/.ssh/id_rsa.pub"
}

variable "machine_type" {
  type    = string
  default = "n4a-highcpu-4"
}

variable "boot_disk_size_gb" {
  type    = number
  default = 50
}
