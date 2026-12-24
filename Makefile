# HELIOS OS build entry points. Every target runs inside the build container.

ENGINE ?= docker
IMAGE  ?= helios-build

.PHONY: container versions

container:
	$(ENGINE) build -t $(IMAGE) -f build/Containerfile build

versions:
	$(ENGINE) run --rm $(IMAGE) dpkg-query -W \
	  mmdebstrap qemu-system-arm qemu-efi-aarch64 e2fsprogs dosfstools python3 git
