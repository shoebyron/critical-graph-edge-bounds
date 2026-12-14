"""Recheck the independent arithmetic from any working directory."""
import five
import harmonic
import six

if __name__=='__main__':
    five.run()
    six.run()
    harmonic.run()
    print('PASS (finite arithmetic only)')
