# Web servers — history

[All categories](../../README.md) · [Choose a tool](README.md)

A web server answers HTTP requests. What it has been asked to do around that task has changed: first share documents, then host many sites and run programs, then hold thousands of open connections, then stand in front of applications, and finally obtain its own certificates and follow services as they move. Most of these jobs were added to servers that already existed, so the generations below overlap heavily.

## Generations

Generations are editorial, overlap, and do not imply that later tools replaced earlier ones.

| Generation                     | Representative tools                             | What changed                                                                      | What stayed hard                                                                     |
| ------------------------------ | ------------------------------------------------ | --------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------ |
| G1 · Research servers          | CERN httpd, NCSA HTTPd                           | Anyone with a Unix machine can publish documents and run scripts behind a URL     | Development depended on a few people at research institutions                        |
| G2 · Modular servers           | Apache HTTP Server, IIS                          | One extensible server hosts many sites, languages and access rules                | A process or thread can be tied up by each open connection                           |
| G3 · Event-driven servers      | LiteSpeed, lighttpd, nginx, OpenLiteSpeed, H2O   | A few processes hold many connections, and the server often fronts an application | Certificates and configuration remain manual work                                    |
| G4 · Automatic HTTPS           | Caddy; later modules for Apache, Angie and nginx | The server obtains and renews its own certificates                                | It needs reachable ports or DNS, durable storage and a working certificate authority |
| Parallel · Application servers | Tomcat, NGINX Unit, FrankenPHP                   | The server runs the application’s language runtime itself                         | Each one suits particular languages                                                  |
| Parallel · Proxies and caches  | HAProxy, Vinyl Cache (Varnish)                   | Load balancing and caching become separate layers                                 | One more component to configure and observe                                          |
| Parallel · Dynamic proxies     | Traefik, Envoy, Pingora                          | Routes come from an API, a service registry or code                               | The control plane becomes part of the serving path’s reliability                     |

```mermaid
flowchart LR
  CERN[CERN httpd] -.->|"smaller alternative wanted"| NCSA[NCSA HTTPd]
  NCSA -->|"1.3 plus patches, 1995"| Apache[Apache HTTP Server]
  LSWS[LiteSpeed Web Server] -->|"open-source edition, 2013"| OLS[OpenLiteSpeed]
  nginx -->|"fork, 2022"| Angie
  nginx -->|"fork, 2024"| freenginx
  nginx -->|"same team, 2017 to 2025"| Unit[NGINX Unit]
  Caddy -->|"embedded in"| FrankenPHP
  Varnish[Varnish Cache] -->|"renamed, 2026"| Vinyl[Vinyl Cache]
  Vinyl -->|"downstream distribution"| VarnishNew[Varnish Cache by Varnish Software]
```

## Research servers: CERN and NCSA

W3C’s history names [nxoc01.cern.ch, later info.cern.ch](https://www.w3.org/History.html), as the first web server. The CERN server’s own change history [begins with version 0.1 in June 1991](https://www.w3.org/Daemon/Features.html). It grew into a full-featured server that could also act as a [caching proxy on a firewall machine](https://www.w3.org/Daemon/), an early form of a role that later became a category of its own. Version 3.0A of 1996-07-15 was the last.

At the National Center for Supercomputing Applications (NCSA), Rob McCool wrote a smaller server. He later recalled that Marc Andreessen wanted something small and simple to use with the Mosaic browser and [found the CERN server “too large and complex”](https://www.apache.org/history/timeline.html). [Beta 0.3 was announced on 1993-04-22](https://lists.w3.org/Archives/Public/www-talk/1993Apr/0133.html) and [1.0, the first non-alpha release of that line, on 1993-12-13](https://lists.w3.org/Archives/Public/www-talk/1993Dec/0163.html), with scripts that followed the new CGI/1.0 convention.

Two of its ideas lasted. CGI let a URL run a program, and [per-directory access files named `.htaccess`](https://web.archive.org/web/19990421111656/http://hoohoo.ncsa.uiuc.edu:80/docs/Upgrade.html) let the owner of a directory change server behaviour without editing the main configuration.

## Apache: from patches to a foundation

NCSA HTTPd stalled after McCool left in mid-1994, and webmasters kept their own fixes. In February 1995 a small group began [combining those patches on a mailing list](https://httpd.apache.org/ABOUT_APACHE.html). On 1995-04-21 Brian Behlendorf announced [“a new public-domain HTTP server based on patches to NCSA’s 1.3 httpd called ‘Apache’”](https://lists.w3.org/Archives/Public/www-talk/1995Apr/0189.html), at version 0.6.2, with content negotiation and several domain names on one server.

The patched code base did not last long. Robert Thau designed a new architecture with [a module API and an adaptive pre-forking process model](https://httpd.apache.org/ABOUT_APACHE.html), and it became the basis of 0.8.8 in August. Apache 1.0 followed: the project’s history gives December 1, while the [announcement text is dated 2 December 1995](https://lists.w3.org/Archives/Public/www-talk/1995Dec/0016.html). By early 1998 NCSA’s own site said its server was [“no longer under development”](https://web.archive.org/web/19980222212602/http://hoohoo.ncsa.uiuc.edu:80/) and recommended Apache. The group [formed the Apache Software Foundation in June 1999](https://www.apache.org/history/timeline.html), which gave a volunteer project a legal home and later housed many others, including Tomcat.

`.htaccess` fitted a business in which many customers shared one machine. Apache’s documentation still describes it as [common in managed and control-panel hosting](https://httpd.apache.org/docs/2.4/howto/htaccess.html), where users have no root access. The same page explains the price: when overrides are allowed, the server looks for the file in every directory along the path, on every request, and hands some control over its behaviour to its users.

Microsoft took another route to wide distribution. It shipped [Internet Information Server free of charge on 1996-02-12](https://news.microsoft.com/source/1996/02/12/microsoft-ships-internet-information-server-free-product-outperforms-unix), and the server became [a component of Windows](https://learn.microsoft.com/en-us/lifecycle/products/internet-information-services-iis). IIS 6.0 moved the listener [into the Windows kernel as HTTP.sys](https://learn.microsoft.com/en-us/iis/get-started/introduction-to-iis/introduction-to-iis-architecture), which queues requests and passes them to separate worker processes.

## Holding many connections: event-driven servers

A server that keeps [a process or thread for each connection](https://blog.nginx.org/blog/inside-nginx-how-we-designed-for-performance-scale) is simple to write and isolates requests well, but idle keep-alive connections still occupy memory. Several projects answered this in the early 2000s with a small number of processes that react to events on many sockets.

- **LiteSpeed Web Server** [1.0 is dated 2003-07-01](https://www.litespeedtech.com/products/litespeed-web-server/release-log-archive). The company calls its design [“event-driven”](https://blog.litespeedtech.com/2013/05/08/announcing-the-release-of-openlitespeed/) and it also sold compatibility. Its timeline lists 2007 as the year it offered LiteSpeed as [an Apache drop-in replacement with cPanel integration](https://www.litespeedtech.com/company/about).
- **lighttpd**, by Jan Kneschke, described itself in March 2003 as a server in which [“everything is handled in one process”](https://web.archive.org/web/20030322154836/http://jan.kneschke.de:80/projects/lighttpd/), aimed at advertising servers and busy PHP sites. It passed PHP requests to other machines over FastCGI, so the web server and the language runtime could scale separately. The earliest dated release found is [1.0.2 on 2004-02-07](https://raw.githubusercontent.com/lighttpd/lighttpd1.4/master/NEWS).
- **nginx** began in 2002. According to F5’s account, Igor Sysoev started it after concluding that [the way Apache handled connections could not scale](https://blog.nginx.org/blog/do-svidaniya-igor-thank-you-for-nginx), with 10,000 concurrent connections as the target. The [first public version, 0.1.0, came out on 2004-10-04](https://nginx.org/2011.html), and [1.0.0 on 2011-04-12](https://nginx.org/2011.html).

Apache changed too. Version 2.0 introduced interchangeable processing modules and [a hybrid of processes and threads](https://httpd.apache.org/docs/2.0/new_features_2_0.html). In 2.4, [released on 2012-02-21](https://news.apache.org/foundation/entry/the_apache_software_foundation_celebrates), the [event module was no longer experimental](https://httpd.apache.org/docs/2.4/new_features_2_4.html); it hands [idle keep-alive connections to a listener thread](https://httpd.apache.org/docs/2.4/mod/event.html) so that workers are free for active requests. “Apache uses a process per connection” is therefore true of one of its modes, not of the current server as a whole.

OpenLiteSpeed brought the LiteSpeed engine to open source with [1.0 on 2013-05-02](https://blog.litespeedtech.com/2013/05/08/announcing-the-release-of-openlitespeed/). At launch the company kept `.htaccess` and control-panel compatibility for its paid edition. OpenLiteSpeed can now [load `.htaccess` rewrite rules](https://docs.openlitespeed.org/config/rewriterules/) when the administrator enables it.

## In front of the application: proxies and runtimes

Once sites became applications, the web server often stopped producing pages. It terminated connections, served images and scripts from disk, and forwarded the rest. Apache [rewrote its proxy module for 2.0](https://httpd.apache.org/docs/2.0/new_features_2_0.html), and nginx’s earliest [change log entries](https://nginx.org/en/CHANGES) already concern proxying.

Two projects made that front layer their whole purpose. HAProxy was [first written in November 2000 and reached 1.0.0 on 2001-12-16](https://www.haproxy.org/download/1.3/src/CHANGELOG); it balances TCP and HTTP across servers. Varnish was [initiated and sponsored by the Norwegian newspaper Verdens Gang](https://vinyl-cache.org/organization/20-years.html), written by Poul-Henning Kamp and [released as 1.0 on 2006-09-20](https://vinyl-cache.org/lists/pipermail/vinyl-announce/2006-September/thread.html). It keeps finished responses so that the application does not have to generate them again.

The opposite approach puts HTTP inside the application’s runtime. [Tomcat](https://tomcat.apache.org/heritage.html) started at Sun as the reference implementation of Java servlets and was donated to Apache in 1999. The nginx team’s [Unit, first released on 2017-09-06](https://unit.nginx.org/CHANGES.txt), ran code in several languages and took its configuration over an API; it has been [archived and unmaintained since October 2025](https://unit.nginx.org/). [FrankenPHP](https://github.com/php/frankenphp), which reached [1.0.0 on 2023-12-07](https://github.com/php/frankenphp/releases/tag/v1.0.0), embeds PHP in Caddy.

## Certificates become the server’s job

HTTPS was an add-on at first. The Apache 1.0 announcement noted that [two vendors had integrated SSL](https://lists.w3.org/Archives/Public/www-talk/1995Dec/0016.html), and mod_ssl became [part of Apache in 2.0](https://httpd.apache.org/docs/2.0/new_features_2_0.html). Even then someone had to buy a certificate, install it and remember to renew it.

Let’s Encrypt [entered public beta on 2015-12-03](https://letsencrypt.org/2015/12/03/entering-public-beta) with free certificates issued through an automated protocol, later standardized as [ACME in RFC 8555](https://datatracker.ietf.org/doc/html/rfc8555). [Caddy 0.8 shipped the next day](https://github.com/caddyserver/caddy/releases/tag/v0.8.0) and used it by default: name a domain in the configuration, and the site is served over HTTPS and renewed. Matthew Holt had [begun Caddy in 2014 as a student](https://github.com/caddyserver/caddy#about), and [its first release was 0.5.0 on 2015-04-28](https://github.com/caddyserver/caddy/releases/tag/v0.5.0).

Other servers added the same capability, mostly as an option rather than a default. For sites on servers without it, a separate client such as Certbot does the job.

| Server             | First built-in ACME support                                                                                                                                                         |
| ------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Caddy              | [0.8, 2015-12-04](https://github.com/caddyserver/caddy/releases/tag/v0.8.0), on by default                                                                                          |
| Traefik            | [By 1.0.0, 2016-07-05](https://github.com/traefik/traefik/blob/v1.0.0/README.md)                                                                                                    |
| Apache HTTP Server | [2.4.33, 2018-03-26](https://lists.apache.org/thread/946hmw3mxz9pog1l9psmdjj62pr7ndf9), as mod_md, [still labelled experimental](https://httpd.apache.org/docs/2.4/mod/mod_md.html) |
| Angie              | [1.5.0, 2024-03-27](https://github.com/webserver-llc/angie/releases/tag/Angie-1.5.0)                                                                                                |
| HAProxy            | [3.2, 2025-05-28](https://www.haproxy.com/blog/announcing-haproxy-3-2), experimental                                                                                                |
| nginx              | [Preview module, 2025-08-12](https://blog.nginx.org/blog/native-support-for-acme-protocol)                                                                                          |

### Caddy’s licence and owners

Caddy also shows how hard it is to fund a free server. On 2017-09-13 the project introduced [paid licences for commercial use of its official binaries](https://caddy.community/t/caddy-commercial-licenses-and-caddy-v0-10-9/2712); the source code stayed under Apache 2.0, so users could still build it themselves. Holt later wrote that the model [did not bring the sustainability he had hoped for](https://caddy.community/t/caddy-and-certmagic-have-new-ownership-no-changes-to-licensing-or-development/9754). [Caddy 1.0.0 dropped the separate binary licence on 2019-04-24](https://github.com/caddyserver/caddy/releases/tag/v1.0.0).

Caddy 2, a redesign with a [JSON configuration API](https://caddyserver.com/docs/api), was [released on 2020-05-04](https://github.com/caddyserver/caddy/releases/tag/v2.0.0). That September Holt announced that [the company apilayer had owned the project for about six months](https://caddy.community/t/caddy-and-certmagic-have-new-ownership-no-changes-to-licensing-or-development/9754), without a licence change. Today the README calls Caddy [a project of ZeroSSL, an HID Global company, and a trademark of Stack Holdings GmbH](https://github.com/caddyserver/caddy#about); HID [announced its acquisition of ZeroSSL on 2024-01-11](https://newsroom.hidglobal.com/hid-enhances-its-pki-offerings-acquisition-trusted-certificate-service-provider-zerossl).

## One task through the generations

The task: serve `/srv/www` at `example.com` over HTTPS and pass `/api` to an application on port 8080. In the 1990s the second half would have been a CGI script on the same machine. With Apache 2.4 it is a virtual host with certificate files that another tool obtains and renews:

```apacheconf
<VirtualHost *:80>
    ServerName example.com
    Redirect permanent "/" "https://example.com/"
</VirtualHost>

<VirtualHost *:443>
    ServerName example.com
    DocumentRoot "/srv/www"
    SSLEngine on
    SSLCertificateFile "/etc/ssl/example.com.crt"
    SSLCertificateKeyFile "/etc/ssl/example.com.key"

    ProxyPass "/api/" "http://127.0.0.1:8080/api/"
    ProxyPassReverse "/api/" "http://127.0.0.1:8080/api/"

    <Directory "/srv/www">
        Require all granted
    </Directory>
</VirtualHost>
```

The nginx version has the same parts. The difference lies in how connections are handled, not in how much the administrator must state:

```nginx
server {
    listen 80;
    server_name example.com;
    return 301 https://$host$request_uri;
}

server {
    listen 443 ssl;
    server_name example.com;
    ssl_certificate     /etc/ssl/example.com.crt;
    ssl_certificate_key /etc/ssl/example.com.key;

    root /srv/www;

    location /api/ {
        proxy_pass http://127.0.0.1:8080;
        proxy_set_header Host $host;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

In Caddy, the certificate, its renewal and the redirect from HTTP [follow from the domain name](https://caddyserver.com/docs/automatic-https):

```caddyfile
example.com {
	root /srv/www
	reverse_proxy /api/* 127.0.0.1:8080
	file_server
}
```

With nginx’s [ACME module](https://nginx.org/en/docs/http/ngx_http_acme_module.html) loaded, the two certificate lines above can point to an issuer instead of files. The `resolver` address depends on the machine, and the module needs a listener on port 80 to answer the HTTP-01 challenge:

```nginx
resolver 127.0.0.53;

acme_issuer letsencrypt {
    uri https://acme-v02.api.letsencrypt.org/directory;
    state_path /var/cache/nginx/acme-letsencrypt;
    accept_terms_of_service;
}

server {
    listen 443 ssl;
    server_name example.com;
    acme_certificate letsencrypt;
    ssl_certificate     $acme_certificate;
    ssl_certificate_key $acme_certificate_key;
    root /srv/www;
}
```

## Configuration that follows containers

The files above assume that the application stays at a known address. Containers start, stop and move, so a fixed list of addresses goes out of date. Traefik’s README at [1.0.0](https://github.com/traefik/traefik/blob/v1.0.0/README.md) stated the problem directly: “a microservices architecture is dynamic”, while traditional reverse proxies are not. Traefik watches Docker, Kubernetes or a service registry and [builds its routes from labels and resources](https://doc.traefik.io/traefik/reference/install-configuration/providers/docker/). Here the `/api` rule belongs to the application’s own container. Traefik serves no files, so the static half of the task needs a second container:

```yaml
services:
  traefik:
    image: traefik:v3.8
    command:
      - --providers.docker=true
      - --providers.docker.exposedbydefault=false
      - --entrypoints.web.address=:80
      - --entrypoints.web.http.redirections.entrypoint.to=websecure
      - --entrypoints.websecure.address=:443
      - --certificatesresolvers.le.acme.email=admin@example.com
      - --certificatesresolvers.le.acme.storage=/acme/acme.json
      - --certificatesresolvers.le.acme.tlschallenge=true
    ports: ["80:80", "443:443"]
    volumes:
      - /var/run/docker.sock:/var/run/docker.sock:ro
      - acme:/acme

  api:
    image: example/api
    labels:
      - traefik.enable=true
      - traefik.http.routers.api.rule=Host(`example.com`) && PathPrefix(`/api`)
      - traefik.http.routers.api.entrypoints=websecure
      - traefik.http.routers.api.tls.certresolver=le
      - traefik.http.services.api.loadbalancer.server.port=8080

volumes:
  acme:
```

The convenience has a cost: the proxy can read the Docker socket, which gives broad control over the host even when the socket file is mounted read-only.

Envoy, [open-sourced as 1.0.0 on 2016-09-12](https://github.com/envoyproxy/envoy/releases/tag/v1.0.0), went further and [receives its hosts, routes and certificates through APIs](https://www.envoyproxy.io/docs/envoy/latest/intro/what_is_envoy). It is usually a part of a platform rather than something configured by hand. [CNCF accepted it on 2017-09-13 and graduated it on 2018-11-28](https://www.cncf.io/projects/envoy/). Cloudflare’s Pingora moves configuration into code: it is [a Rust framework, open-sourced on 2024-02-28](https://blog.cloudflare.com/pingora-open-source/), for writing a proxy.

## HTTP/2 and HTTP/3

[HTTP/2](https://datatracker.ietf.org/doc/html/rfc7540) was published in May 2015 and [HTTP/3](https://datatracker.ietf.org/doc/html/rfc9114), which runs over QUIC instead of TCP, in June 2022. Several servers supported each one before its final text. A proxy that speaks the new version to browsers can still speak HTTP/1.1 to the application, so sites could adopt them without changing the application.

| Server               | HTTP/2                                                                                                                              | HTTP/3                                                                                                                                           |
| -------------------- | ----------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------ |
| H2O                  | [1.0.0, 2015-02-18](https://github.com/h2o/h2o/releases/tag/v1.0.0)                                                                 | [Experimental](https://github.com/h2o/h2o)                                                                                                       |
| LiteSpeed Web Server | [5.0, 2015-04-17](https://www.litespeedtech.com/products/litespeed-web-server/release-log-archive)                                  | [July 2019](https://download.litespeedtech.com/latest-techs/litespeed-is-first); OpenLiteSpeed in September 2019                                 |
| Caddy                | [0.5.0, 2015-04-28](https://github.com/caddyserver/caddy/blob/v0.5.0/README.md)                                                     | [On by default in 2.6, 2022-09-20](https://github.com/caddyserver/caddy/releases/tag/v2.6.0)                                                     |
| IIS                  | [IIS 10, in Windows 10 and Windows Server 2016](https://learn.microsoft.com/en-us/iis/get-started/whats-new-in-iis-10/http2-on-iis) | [Opt-in from Windows Server 2022](https://techcommunity.microsoft.com/blog/networkingblog/enabling-http3-support-on-windows-server-2022/2676880) |
| nginx                | [1.9.5, 2015-09-22](https://nginx.org/en/CHANGES)                                                                                   | [1.25.0, 2023-05-23](https://nginx.org/en/CHANGES), [still labelled experimental](https://nginx.org/en/docs/http/ngx_http_v3_module.html)        |
| Apache HTTP Server   | [2.4.17, 2015-10-13](https://lists.apache.org/thread/nx9stoo3zz9gk1hzmfoo5qbcvossblr2)                                              | [No module in the 2.4 documentation](https://httpd.apache.org/docs/2.4/mod/)                                                                     |
| HAProxy              | [1.8](https://www.haproxy.com/blog/whats-new-haproxy-1-8), [2017-11-26](https://www.haproxy.org/)                                   | [2.6, 2022-05-31](https://www.haproxy.com/blog/announcing-haproxy-2-6), experimental at release                                                  |
| lighttpd             | [1.4.56, 2020-11-29](https://www.lighttpd.net/2020/11/29/1.4.56/)                                                                   | No official statement found                                                                                                                      |

LiteSpeed claims to have been [the first web server with HTTP/2](https://blog.litespeedtech.com/2015/05/20/litespeed-web-server-the-worlds-first-web-server-to-offer-http2-support/). H2O 1.0.0 is dated before LiteSpeed 5.0, and Caddy 0.5.0 eleven days after it, so the claim depends on how a web server and full support are defined.

## Who controls the project

Two of these projects have split in recent years, and the people involved mostly describe the disputes as being about decisions and names rather than technology.

**nginx.** Sysoev [founded a company around nginx in July 2011](https://nginx.org/2011.html) and promised that the code would stay under its BSD licence. F5 [completed its acquisition of the company on 2019-05-09](https://www.f5.com/company/news/press-releases/f5-completes-acquisition-of-nginx), and [announced Sysoev’s departure on 2022-01-18](https://blog.nginx.org/blog/do-svidaniya-igor-thank-you-for-nginx). A company [founded by former NGINX employees](https://en.angie.software/company/) released the fork [Angie 1.0.0 in October 2022](https://github.com/webserver-llc/angie/releases/tag/Angie-1.0.0). On 2024-02-14 the long-time developer Maxim Dounin [announced freenginx](https://mailman.nginx.org/pipermail/nginx-devel/2024-February/K5IC6VYO2PB7N4HRP2FUQIBIBCGP4WAU.html), saying that F5 management had overridden the project’s security policy and that he no longer saw nginx as developed for the public good; that is his account. nginx itself remains open source, [moved its development to GitHub in September 2024](https://nginx.org/2024.html) and still [releases regularly](https://nginx.org/news.html).

**Varnish.** The open-source project and the company Varnish Software shared a name for years. In September 2025 Kamp wrote that the company’s lawyers held that [nobody could use “Varnish Cache” without its permission](https://vinyl-cache.org/organization/20-years.html), and that the project would rename itself. [Vinyl Cache 9.0.0 followed on 2026-03-16](https://vinyl-cache.org/releases/rel9.0.0.html). The project [calls itself the continuation of the original](https://vinyl-cache.org/organization/on_vinyl_cache_and_varnish_cache.html), while Varnish Software uses the old name for [its distribution of Vinyl Cache](https://www.varnish.org/index.html).

**Apache** is arranged differently. The Apache Software Foundation owns the name, a [committee of contributors runs the project](https://httpd.apache.org/ABOUT_APACHE.html), and it [released 2.4.72 on 2026-12-09](https://httpd.apache.org/).

## What became easier and what remained hard

Publishing a site over HTTPS has gone from a purchase, a build option and a calendar reminder to a domain name in a file. One small machine can hold many idle connections, and a proxy can follow services without being edited.

Some problems moved instead of disappearing. Automatic certificates rely on an outside authority and on stored keys that survive a restart. Dynamic routing relies on the system that supplies the routes. Newer servers such as Caddy, [Static Web Server](https://github.com/static-web-server/static-web-server) and Pingora are written in Go or Rust, languages with stronger memory safety than C, while the C servers keep fixing memory errors: [nginx’s December 2026 releases](https://nginx.org/news.html) corrected several. Whichever server is chosen, it faces the internet directly, so how quickly its fixes are installed matters more than its generation.
