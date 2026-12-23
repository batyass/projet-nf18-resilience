#!/usr/bin/python3

def quote(s):
  if s:
    return '\'%s\'' % s
  else:
    return 'NULL'
