# UQLab Streamlit Documentation

Welcome to the UQLab Streamlit documentation. This directory contains comprehensive documentation organized by category for easy navigation.

## 📚 Documentation Structure

### 🔧 [Setup](./setup/)
Installation, configuration, and environment setup guides:
- [MinIO Setup](./setup/minio.md) - MinIO object storage configuration
- [UV & Ruff Setup](./setup/uv-ruff.md) - Modern Python tooling setup

### 🏗️ [Architecture](./architecture/)
System design, patterns, and technical decisions:
- **[UQLab flow](./UQLAB_FLOW.md)** — canonical: experiments, fit/predict, signal_table, disentanglement
- [uq-flow.md](./architecture/uq-flow.md) — redirect only
- [MinIO Storage Implementation](./architecture/minio-storage.md) - Object storage architecture
- [Architecture Clarification](./architecture/ARCHITECTURE_CLARIFICATION.md) - Package boundaries and responsibilities
- [Architecture Improvement Proposal](./architecture/ARCHITECTURE_IMPROVEMENT_PROPOSAL.md) - Proposed architecture improvements
- [Complete System Flow](./architecture/COMPLETE_SYSTEM_FLOW.md) - End-to-end flow from UI to evaluation
- [Final Architecture Decision](./architecture/FINAL_ARCHITECTURE_DECISION.md) - Finalized architecture decisions
- [Terminology Clarification](./architecture/TERMINOLOGY_CLARIFICATION.md) - Runners vs runner terminology

### ✨ [Features](./features/)
Feature documentation and user guides:
- [Sweep Grouping](./features/sweep-grouping.md) - Experiment sweep grouping functionality

### 🔍 [Troubleshooting](./troubleshooting/)
Bug fixes, issues, and debugging guides:
- [ResNet Feature Extractor Fix](./troubleshooting/resnet-feature-extractor.md) - ResNet training mode issues
- [Progressive UI Fixes](./troubleshooting/progressive-ui.md) - UI component improvements
- [Startup Issues](./troubleshooting/startup-issues.md) - Application startup problems

### 🔌 [API](./api/)
API documentation, endpoints, and schemas:
- *Coming soon*

### 🚀 [Deployment](./deployment/)
Deployment guides, CI/CD, and infrastructure:
- *Coming soon*

### 🔄 [Migration](./migration/)
Migration guides, reorganization proposals, and import maps:
- [Package Reorganization Proposal](./migration/PACKAGE_REORGANIZATION_PROPOSAL.md) - Restructuring the package layout
- [Import Guide](./migration/IMPORT_GUIDE.md) - Import paths and shims after the package reorganization

### 💻 [Development](./development/)
Development workflows and contributing guides:
- [Execution Flow and Config Guide](./development/EXECUTION_FLOW_AND_CONFIG_GUIDE.md) - Run commands and folder map
- [Dependency Analysis and Recommendation](./development/DEPENDENCY_ANALYSIS_AND_FINAL_RECOMMENDATION.md) - Dependency audit and cleanup proposal

## 🔍 Quick Navigation

### By Topic

**Storage & Infrastructure**
- [MinIO Setup](./setup/minio.md)
- [MinIO Implementation](./architecture/minio-storage.md)

**Architecture & Design**
- [Architecture Clarification](./architecture/ARCHITECTURE_CLARIFICATION.md)
- [Architecture Improvement Proposal](./architecture/ARCHITECTURE_IMPROVEMENT_PROPOSAL.md)
- [Complete System Flow](./architecture/COMPLETE_SYSTEM_FLOW.md)
- [Final Architecture Decision](./architecture/FINAL_ARCHITECTURE_DECISION.md)
- [Terminology Clarification](./architecture/TERMINOLOGY_CLARIFICATION.md)

**Development & Migration**
- [Execution Flow and Config Guide](./development/EXECUTION_FLOW_AND_CONFIG_GUIDE.md)
- [Dependency Analysis and Recommendation](./development/DEPENDENCY_ANALYSIS_AND_FINAL_RECOMMENDATION.md)
- [Import Guide](./migration/IMPORT_GUIDE.md)
- [Package Reorganization Proposal](./migration/PACKAGE_REORGANIZATION_PROPOSAL.md)

**Machine Learning**
- [ResNet Feature Extractor Fix](./troubleshooting/resnet-feature-extractor.md)
- [Sweep Grouping](./features/sweep-grouping.md)

**UI & Frontend**
- [Progressive UI Fixes](./troubleshooting/progressive-ui.md)
- [Startup Issues](./troubleshooting/startup-issues.md)

**Development Tools**
- [UV & Ruff Setup](./setup/uv-ruff.md)

### By Date (Most Recent First)

1. [Startup Issues](./troubleshooting/startup-issues.md)
2. [Progressive UI Fixes](./troubleshooting/progressive-ui.md)
3. [Sweep Grouping](./features/sweep-grouping.md)
4. [ResNet Feature Extractor Fix](./troubleshooting/resnet-feature-extractor.md)
5. [MinIO Implementation](./architecture/minio-storage.md)
6. [MinIO Setup](./setup/minio.md)
7. [UV & Ruff Setup](./setup/uv-ruff.md)
8. [Architecture Clarification](./architecture/ARCHITECTURE_CLARIFICATION.md)
9. [Architecture Improvement Proposal](./architecture/ARCHITECTURE_IMPROVEMENT_PROPOSAL.md)
10. [Complete System Flow](./architecture/COMPLETE_SYSTEM_FLOW.md)
11. [Final Architecture Decision](./architecture/FINAL_ARCHITECTURE_DECISION.md)
12. [Terminology Clarification](./architecture/TERMINOLOGY_CLARIFICATION.md)
13. [Execution Flow and Config Guide](./development/EXECUTION_FLOW_AND_CONFIG_GUIDE.md)
14. [Dependency Analysis and Recommendation](./development/DEPENDENCY_ANALYSIS_AND_FINAL_RECOMMENDATION.md)
15. [Import Guide](./migration/IMPORT_GUIDE.md)
16. [Package Reorganization Proposal](./migration/PACKAGE_REORGANIZATION_PROPOSAL.md)

## 📝 Documentation Guidelines

### For Contributors

When adding new documentation:

1. **Choose the right category**:
   - `setup/` - Installation and configuration
   - `architecture/` - Design and technical decisions
   - `features/` - User-facing functionality
   - `troubleshooting/` - Bug fixes and issues
   - `api/` - API reference
   - `deployment/` - Deployment and infrastructure
   - `development/` - Development workflows
   - `migration/` - Migration guides and import maps

2. **Follow naming conventions**:
   - Use lowercase with hyphens: `my-feature.md`
   - Be descriptive but concise
   - Avoid redundant prefixes (category is in path)

3. **Update this index**:
   - Add your document to the appropriate section
   - Include a brief description
   - Update the "By Date" section

4. **Use consistent formatting**:
   - Start with a clear title (H1)
   - Include a brief overview
   - Use sections and subsections
   - Add code examples where relevant
   - Include links to related docs

### Documentation Standards

- **Clear and concise**: Write for your audience
- **Well-structured**: Use headings and sections
- **Code examples**: Include practical examples
- **Up-to-date**: Keep documentation current
- **Cross-referenced**: Link to related docs

## 🔗 Related Resources

- [Main README](../README.md) - Project overview and quick start
- [GitHub Issues](../GITHUB_ISSUES.md) - Known issues and tracking
- [Changelog](../CHANGELOG.md) - Version history (if available)

## 📧 Need Help?

If you can't find what you're looking for:
1. Check the [Troubleshooting](./troubleshooting/) section
2. Search the documentation using your editor's search
3. Check the main [README](../README.md)
4. Open an issue on GitHub

---

*Last updated: 2026-06-18*
