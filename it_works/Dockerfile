# FROM nvidia/cuda:12.4.1-runtime-ubuntu22.04
# FROM nvidia/cuda:12.4.1-base-ubuntu22.04 
# ENV DEBIAN_FRONTEND=noninteractive

# # 1. Install Python 3.11 and system dependencies
# RUN apt-get update && apt-get install -y software-properties-common \
#     && add-apt-repository ppa:deadsnakes/ppa \
#     && apt-get update && apt-get install -y \
#     python3.11 \
#     python3.11-dev \
#     python3.11-distutils \
#     curl \
#     libgl1-mesa-glx \
#    # libxi6 \
#    #libxrender1 \
#     #libxkbcommon0 \
#     #libsm6 \
#     #libxext6 \
#     && rm -rf /var/lib/apt/lists/*

# # 2. Setup Pip and BPY
# RUN curl -sS https://bootstrap.pypa.io/get-pip.py | python3.11
# RUN python3.11 -m pip install --upgrade pip
# RUN python3.11 -m pip install bpy

# WORKDIR /app

# # 3. Updated Filenames
# COPY blender_control.py .
# COPY blender_monitor.py .

# RUN mkdir input output

# # 4. Run the renamed control script
# CMD ["python3.11", "blender_control.py"]
FROM nvidia/cuda:12.4.1-base-ubuntu22.04
ENV DEBIAN_FRONTEND=noninteractive

# RUN apt-get update && apt-get install -y software-properties-common \
#     && add-apt-repository ppa:deadsnakes/ppa \
#     && apt-get update && apt-get install -y \
#     python3.11 \
#     python3.11-distutils \
#     curl \
#     && rm -rf /var/lib/apt/lists/*

RUN apt-get update && apt-get install -y --no-install-recommends \
    software-properties-common \
    && add-apt-repository ppa:deadsnakes/ppa \
    && apt-get update && apt-get install -y --no-install-recommends \
    python3.11 \
    python3.11-venv \
    python3.11-dev \
    curl \
    libgl1-mesa-glx \
    libxi6 \
    libxrender1 \
    libxkbcommon0 \
    libsm6 \
    libxext6 \
    && rm -rf /var/lib/apt/lists/*


    
RUN curl -sS https://bootstrap.pypa.io/get-pip.py | python3.11 \
    && python3.11 -m pip install --no-cache-dir --upgrade pip \
    && python3.11 -m pip install --no-cache-dir bpy

WORKDIR /app

COPY blender_control.py .
COPY blender_monitor.py .

RUN mkdir input output

CMD ["python3.11", "blender_control.py"]