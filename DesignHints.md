### Design Hints

We all have opinions about good design. Here are a couple of good,
short papers about software design:

* [Hints on Computer System Design](http://research.microsoft.com/en-us/um/people/blampson/33-Hints/WebPage.html) by [Butler Lampson](https://en.wikipedia.org/wiki/Butler_Lampson)
* [Taste for Makers](http://www.paulgraham.com/taste.html) by [Paul Graham](https://en.wikipedia.org/wiki/Paul_Graham_(computer_programmer))

### Random Hints

The rest of this page is a collection of principles, which you might
find useful.  They'll be organized over time. They are written in
FIFO.

**All these hints have exceptions.** However, please limit them
for the sake of your users.

#### Don't Exit or Print

The introduction of web APIs has eliminated the problem of random error messages
and system exits from APIs. The implementer of a web API cannot print error messages
to the console of the client nor can it force the client to exit. Ordinary
programming libraries (aka APIs) should follow this same principle.

System exits and print statements are side effects that assume a
particular execution path, which in turn assumes the end-user has all
the context necessary to interpret the event (exit or
print). Libraries can't know all their uses, and by making assumptions
about execution context, library designers limit their applicability.

When a library executes a system exit, it assumes that the caller cannot
continue after the event that caused the system exit. That is a big
assumption, especially given the complexity of execution contexts that
exist today. You might be calling the function from within a web API,
for example, which makes the server's job more complicated, because
a response is expected on the other end of the HTTP request, always.
You can't know that.

Instead of a system exit, through a reasonable exception which contains
the context describing the error. If the programming language doesn't
have exceptions, return an error, which describes the error. Give
enough structured context that it can be passed on programmatically
to the end-user. Consider that it might have to pass through
an internationalization layer or be translated to some other medium
besides text.

A common use for print statements is to provide information about the
state of the computation. This might be to display error messages or
to announce progress has been made. The former is often for programmers'
eyes only and the later is often not delivered in a way that can
be practical to transmit to the user -- again, think of progress bars
in GUIs.

Instead of print statements, use a logger to help provide the context
to the programmer debugging a problem. The log function can collect
the execution context, e.g. from whence the function is called, the
process ID, and the user's browser. That context can be passed along
with the error message to give the programmer a complete picture of
what's going on.
