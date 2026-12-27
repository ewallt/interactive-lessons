# Build and Publish Protocol

Use this workflow when the user asks you to build and publish a project whose source and build process are ready. The user can name the project in ordinary language. Resolve it through the [Resource Index](../../RESOURCE-INDEX.md) or the project's own documentation.

Reading or editing this guide alone does not authorize deployment. When asked to publish, carry out the full workflow and make routine decisions independently. Ask only when a consequential choice is unresolved, such as exposing private material or replacing an unrelated publication.

## 1. Inspect the project

Locate the authoritative source, build instructions, dependencies, tests and expected result. Check the target repository, branch, hosting configuration and existing deployment workflow. Identify what should appear in the finished product, including any distinction between a demo and the full version.

## 2. Choose a location

Compare relevant neighboring projects. Prefer the existing public URL for updates. For new work, choose a stable path that fits the repository and is easy to find. Consider relative links, shared components and future rebuilds. For a static site, use a directory with `index.html` if the host supports it. If automation generates the site, follow its output conventions. Avoid unrelated restructuring.

## 3. Build

Run the documented build from the correct directory. Make small changes to defaults or paths if needed for repeatable publishing. Preserve the authoritative source and regenerate outputs from it. Review the changes for unintended files, private data and broken dependencies.

## 4. Verify locally

Run the project's checks. Compare the result with the source for completeness and order. Exercise the main user interaction and check assets and navigation under the intended hosting path. Include mobile, audio or other relevant behavior where possible. Fix failures and rebuild before publishing.

## 5. Document and publish

Record the source location, exact rebuild and verification commands, output path and public URL in the appropriate local guide. Update relevant navigation, such as a catalog, table of contents or Resource Index. Keep index entries brief and link to the product and source where useful.

Review the final diff. Commit only the intended changes and use the established deployment process. Include generated files in Git only when the publishing workflow calls for them. Preserve unrelated work and existing links.

## 6. Confirm delivery

Check deployment status and open the actual public URL. Verify a distinctive detail of the current build, test the main interaction and follow the new navigation links. A successful commit alone cannot confirm publication. If deployment is pending, monitor it and retry. If blocked, identify the failed stage and what remains unverified.

Return the public link, a brief summary of changes and checks, and any limitations. Include the source or commit link for future maintenance.
