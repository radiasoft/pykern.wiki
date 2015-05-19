### Repository Management

#### Problem

We need to be able to manage packages _natively_ across multiple platforms.
Users expect to be able to uninstall a package using the native tools.

Channels are cross platform. If you are running an alpha version of
RadTrack, you will have whatever version of RadTrack, operating system,
etc. that's there.

Servers need to be maintained, but so do end-user machines. If we were
server-only, we could use the native package managers, e.g. yum, to
maintain a repo of software.

Even then, the concept of "base image" is missing from most package
managers. You are continually updating an image on a virtual machine
either incrementally or as a whole. For example, you install Fedora 21
in a Docker image running on Fedora 21 in a VirtualBox VM on a
Microsoft Windows desktop. Or, you are running the same F21 image on
CentOS 6.6. You apply updates incrementally. You don't want to download
the whole 2GB image each update.

We may eventually have mobile apps, which will require tight
integration with 3rd party repos.

#### History

[Bivio::Util::Release](http://www.bivio.biz/src/ShellUtil.Release)
builds, deploys, and installs packages. It has a concept of streams,
which is list of packages with a name. The packages themselves are
RPMs. `Release` is bound to RPMs including a simple templating mechanism
to allow RPMs to be very short:

```
Requires: Bivio-bOP perl2html
%define perl_root Artisans
%define perl_exe_prefix a

_b_release_include('perl-app.include');
```

The code to implement this type of templating is short.

Many of the policies are fixed, e.g. versioning is [chronological](http://www.viarob.com/my/page/Major_Release_Syndrome).

One thing we've learned over the years is that creating RPMs is relatively
easy if you make certain assumptions.

We have also learned how to assemble platform specific edits so that
they do not conflict with RPMs.

#### Research

There are a few cross-platform package managers, but they are non-native.

* [Conda](http://conda.pydata.org) has no support for RPMs, MSIs, etc.
* [Zero Install](http://0install.net) has compatibility with native
package managers, but its packages are a different format, and intended
to be cross platform.

There don't seem to be other package managers that claim to be cross
platform. There are many installer builders, but this is a subproblem.

[Salt](http://docs.saltstack.com) is a cross platform devops automation
platform. It doesn't speak about packages per se, but it does talk about
configuration. The majority of other infrastructure management tools, e.g.
Ansible. [Puppet](http://docs.puppetlabs.com/puppet/) is
cross platform, but it seems to have less support than Salt these days.
[Fabric](http://docs.fabfile.org) is an alternative, but again, it
has less traction than Salt, and seems to be more push oriented. Salt
seems to deal with offline servers better than Fabric or Puppet.

Here are some good comparisons:

* [Moving away from Puppet: SaltStack or Ansible?](http://ryandlane.com/blog/2014/08/04/moving-away-from-puppet-saltstack-or-ansible/)
* [Salt vs. Ansible](http://jensrantil.github.io/salt-vs-ansible.html)
* [Managing Linux server configs with the SaltStack](http://techarena51.com/index.php/getting-started-with-saltstack/)

#### RPM-based

For the most part, we'll be dealing with Linux systems. The installers
for Windows and Darwin are for bootstrapping VirtualBox.

In the past, we have used RPM-based configuration management, that is,
all the changes were made by RPMs themselves. This makes the deployment
manager much simpler.

#### Guests and hosts

Is a VM a separate system to be maintained from the host system? It seems so.
The guest and host need to run separate updaters, because they are different
targets.

A host needs to instatiate a guest. Once installed, the host needs to checkin
on the guest periodically to make sure it stays running. This can be part
of the host's configuration. There may be multiple hosts.

A host version is related to a guest version. The relationship is such that
a guest depends on the host version, not the reverse. It probably has to be
a `>=` relationship like `pip` allows.

With Salt, the client will install a minion. The minion needs to have a key
on the master. That should be delivered by the bootstrap, not blindly accepted
by the master. There probably needs to be an account to identify the minion, too.
That would be the only way the minion would get its key so that we would know
which user (email) is bound to which client.

The host will have to provide a different Salt key to the guest. This
needs to be communicated with the bootstrap.
