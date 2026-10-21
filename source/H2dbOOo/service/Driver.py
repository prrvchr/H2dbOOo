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

import unohelper

from h2db.sdbc.driver import Driver as SdbcDriver
from h2db.sdbcx.driver import Driver as SdbcxDriver

from h2db.unotool.helper import getConfiguration

from h2db.configuration import g_identifier

from threading import RLock

# pythonloader looks for a static g_ImplementationHelper variable
g_ImplementationHelper = unohelper.ImplementationHelper()
g_ImplementationName = 'io.github.prrvchr.H2dbOOo.Driver'
g_ServiceNames = ('io.github.prrvchr.H2dbOOo.Driver',
                  'com.sun.star.sdbc.Driver')

# XXX: This class is simply a bootstrap to enable the following:
# XXX: - Provide a single entry for different services meeting the required API levels
# XXX: - Log any errors that occur while loading the Java driver


class Driver():
    def __new__(cls, ctx):
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    config = getConfiguration(ctx, g_identifier)
                    level = config.getByName('ApiLevel')
                    instance = SdbcDriver if level == 0 else SdbcxDriver
                    cls._instance = instance(ctx, config, cls._lock, level, g_ImplementationName)
        return cls._instance

    _instance = None
    _lock = RLock()


g_ImplementationHelper.addImplementation(Driver,                          # UNO object class
                                         g_ImplementationName,            # Implementation name
                                         g_ServiceNames)                  # List of implemented services
