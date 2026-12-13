from unittest import TestCase

from alarmdecoder.event import event


class Source(object):
    on_test = event.Event('Test event')


class TestEvent(TestCase):
    def test_handler_rewiring_during_fire(self):
        # A handler that removes and re-adds handlers while the event is
        # firing (as reconnecting from on_close does) must not cause any
        # handler to be skipped or called twice.
        source = Source()
        calls = []

        def first(sender):
            calls.append('first')
            source.on_test.remove(first)
            source.on_test.add(first)

        def second(sender):
            calls.append('second')

        source.on_test += first
        source.on_test += second

        source.on_test()

        self.assertEqual(calls, ['first', 'second'])
