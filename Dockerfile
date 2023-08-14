FROM quay.io/centos/centos:7.8.2003
USER root

RUN ln -sf /usr/share/zoneinfo/Asia/Shanghai /etc/localtime && \
    yum install epel-release -y && \
    yum install  python-pip -y && \
    yum install gcc openssl-devel bzip2-devel sqlite-devel libffi-devel zlib-devel python-devel openldap-devel make -y

RUN curl https://www.python.org/ftp/python/3.10.11/Python-3.10.11.tgz --output /tmp/Python-3.10.11.tgz
RUN cd /tmp && \
    tar xzf Python-3.10.11.tgz && \
    cd /tmp/Python-3.10.11 && \
    ./configure --enable-optimizations && \
    make install && \
    ln -sf /usr/local/bin/python3.10 /usr/bin/python3 && \
    ln -sf /usr/local/bin/pip3.10 /usr/bin/pip3 && \
    cd /tmp && \
    rm -rf Python-3.10.11.tgz && \
    rm -rf /tmp/Python-3.10.11 \
WORKDIR /opt/

#COPY oma/ /opt/
#RUN cd /opt/oma && pip3 install -r requirements.txt