FROM quay.io/centos/centos:7.8.2003
USER root
RUN ln -sf /usr/share/zoneinfo/Asia/Shanghai /etc/localtime
RUN yum install gcc openssl-devel bzip2-devel sqlite-devel libffi-devel zlib-devel python-devel openldap-devel make -y
RUN curl https://www.python.org/ftp/python/3.10.11/Python-3.10.11.tgz --output /tmp/Python-3.10.11.tgz
WORKDIR /tmp
RUN tar xzf Python-3.10.11.tgz
WORKDIR /tmp/Python-3.10.11
RUN ./configure --enable-optimizations && make install
RUN ln /usr/local/bin/python3.10 /usr/bin/python3 && ln /usr/local/bin/pip3.10 /usr/bin/pip3
WORKDIR /tmp
RUN rm -rf Python-3.10.11.tgz && rm -rf /tmp/Python-3.10.11
WORKDIR /