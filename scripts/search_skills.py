"""Prepare a public query for the approved GitHub connector without networking."""
import sys
if not sys.argv[1:]:sys.exit('Supply public keywords only')
print(' '.join(sys.argv[1:])+' agent skills')
