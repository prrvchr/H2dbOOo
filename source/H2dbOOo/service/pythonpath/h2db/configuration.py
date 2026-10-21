#!
# -*- coding: utf-8 -*-

"""
╔════════════════════════════════════════════════════════════════════════════════════╗
║                                                                                    ║
║   Copyright (c) 2020-26 https://prrvchr.github.io                                  ║
║                                                                                    ║
║   This Source Code Form is subject to the terms of the Mozilla Public              ║
║   License, v. 2.0. If a copy of the MPL was not distributed with this              ║
║   file, You can obtain one at https://mozilla.org/MPL/2.0/.                        ║
║                                                                                    ║
╚════════════════════════════════════════════════════════════════════════════════════╝
"""

# General configuration
g_catalog = 'H2'
g_dbname = f'{g_catalog}db'
g_extension = f'{g_dbname}OOo'
g_identifier = f'io.github.prrvchr.{g_extension}'
g_service = f'{g_identifier}.Driver'

# DataBase configuration
g_protocol = 'juda:h2:'
g_url = 'sdbc:embedded:h2'
g_user = 'SA'
g_options = ''
g_create = ''
g_exist = ';IFEXISTS=TRUE'
g_path = True
g_driver = ''
g_shutdown = ''

g_memory = 'juda:h2:mem:dbversion'

g_defaultlog = f'{g_identifier}.Driver'
g_errorlog = f'{g_identifier}.Error'
g_basename = 'Driver'

g_version = '1.3.0'
