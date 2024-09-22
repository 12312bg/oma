# -*- coding: utf-8 -*-
"""
@Author  : llq
@Time    : 2024/3/19 17:03
@Function: 
@version :  1.0
@Desc    :  None
"""

from .openstack_except import exception_pass, exception_handler


class ZoneActive:
    @exception_pass
    def get_zones(self, opensdk, **kwargs):
        zones = opensdk.conn.compute.availability_zones(details=True, **kwargs)
        return zones

    @exception_pass
    def get_service(self, opensdk, **kwargs):
        """获取nova-computer服务"""
        return opensdk.conn.compute.services(**kwargs)


class ProjectAction:
    @exception_pass
    def get_project(self, opensdk, **kwargs):
        projects = opensdk.conn.list_projects(**kwargs)
        return projects


class DomainAction:
    @exception_pass
    def get_domain(self, opensdk, **kwargs):
        domains = opensdk.conn.list_domains(**kwargs)
        return domains


project_action = ProjectAction()
zone_action = ZoneActive()
domain_action = DomainAction()
