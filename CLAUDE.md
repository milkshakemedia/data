# CLAUDE.md - FiveThirtyEight Data Repository Guide

## Repository Overview

This is the **FiveThirtyEight Data Repository**, containing datasets and analysis code used in articles published on https://fivethirtyeight.com/. The repository serves as a public archive of data journalism work, making datasets accessible for research, education, and reproducibility.

**Official Website**: https://data.fivethirtyeight.com/

### Purpose
- Archive datasets used in FiveThirtyEight articles
- Enable reproducibility of published analyses
- Provide public access to curated data for research and education
- Support data journalism transparency

### Licensing
- **Data**: [Creative Commons Attribution 4.0 International License](http://creativecommons.org/licenses/by/4.0/)
- **Code**: [MIT License](http://opensource.org/licenses/MIT/)

## Repository Structure

### Root Level Organization

```
/
├── README.md           # Brief repository overview
├── LICENSE             # CC-BY 4.0 license text
├── index.csv           # Master index mapping datasets to articles
├── .gitattributes      # Git configuration
├── .gitignore          # Git ignore patterns
└── [dataset-name]/     # Individual dataset directories (100+ folders)
```

### Dataset Directory Structure

Each dataset follows this consistent pattern:

```
[dataset-name]/
├── README.md           # Dataset documentation (REQUIRED)
├── *.csv               # One or more CSV data files
├── *.py                # Optional: Python analysis scripts
├── *.R                 # Optional: R analysis scripts
├── *.ipynb             # Optional: Jupyter notebooks
└── [subdirectories]/   # Optional: Time-stamped or categorized data
```

#### Common Directory Examples:
- `candy-power-ranking/` - Static dataset with single CSV
- `nfl-elo/` - Live-updating dataset with external data link
- `potential-candidates/` - Versioned data with date-stamped subdirectories
- `pollster-ratings/` - Multiple related CSV files

## File Naming Conventions

### README Files
- **Standard**: `README.md` (uppercase)
- **Variants observed**: `readme.md` (lowercase) - both are acceptable but uppercase is preferred

### Data Files
- **Format**: Descriptive kebab-case names (e.g., `candy-data.csv`, `nfl_elo.csv`)
- **Conventions**:
  - Use lowercase letters
  - Separate words with hyphens or underscores (hyphens preferred)
  - Keep names descriptive and concise
  - Include version/date in filename if dataset updates (e.g., `2015_01_14/`)

### Code Files
- **Python**: `.py` extension (e.g., `radio.py`, `p_hacking.R`)
- **R Scripts**: `.R` extension (e.g., `unisex_names.R`)
- **Notebooks**: `.ipynb` extension (e.g., `obama_commutation_categories.ipynb`)

## Dataset README Standards

Every dataset README should follow this structure:

### Required Sections

1. **Title** (H1 heading matching dataset name)
2. **Story Link** - Link to the FiveThirtyEight article
3. **File Description** - List and describe each data file
4. **Data Dictionary** - Table describing all columns/fields

### Recommended README Template

```markdown
# [Dataset Title]

This folder contains the data behind the story [Article Title](article-url).

`filename.csv` includes [brief description].

The data contains the following fields:

Header | Description
-------|------------
field1 | Description of field1
field2 | Description of field2
...    | ...
```

### Additional Elements (Optional)
- **Front matter** (YAML) with external data links for live datasets:
  ```yaml
  ---
  files:
    - https://projects.fivethirtyeight.com/api/data.csv
  ---
  ```
- Data collection methodology
- Notes on data quality or limitations
- Attribution for source data
- Analysis methodology notes

## The Index File

`index.csv` is the master registry of all datasets:

**Columns**:
- `dataset_url` - GitHub URL to the dataset folder
- `article_url` - FiveThirtyEight article URL
- `live` - Boolean flag indicating if dataset is actively updated

**Purpose**: Maps datasets to their corresponding articles, enables programmatic discovery

## Development Workflows

### Adding a New Dataset

1. **Create dataset directory**
   ```bash
   mkdir [dataset-name]
   cd [dataset-name]
   ```

2. **Add data files**
   - Place CSV files with descriptive names
   - Ensure data is clean and properly formatted
   - Use consistent delimiters (commas preferred)

3. **Create README.md**
   - Follow the standard template above
   - Include complete data dictionary
   - Link to the published article
   - Document any data processing steps

4. **Add analysis code** (if applicable)
   - Include scripts that generated or analyzed the data
   - Add comments explaining methodology
   - List dependencies/requirements if needed

5. **Update index.csv**
   - Add entry mapping dataset to article
   - Set `live` flag if dataset updates regularly

6. **Commit with descriptive message**
   ```bash
   git add [dataset-name]/
   git commit -m "Add [dataset name] dataset for [article title]"
   ```

### Updating an Existing Dataset

**For static datasets**:
- Update CSV files in place
- Document changes in README
- Commit with message explaining update

**For live datasets**:
- If data is fetched from external API, update the YAML front matter URL
- For datasets with versioning, create new timestamped subdirectory:
  ```
  dataset-name/
  ├── 2015_01_14/
  ├── 2015_01_30/
  └── README.md
  ```

### README Maintenance

When updating README files:
- Maintain consistent formatting with existing READMEs
- Keep data dictionaries complete and accurate
- Update article links if they change
- Ensure tables are properly formatted (use markdown tables)
- Check that all files in the directory are documented

## Key Conventions for AI Assistants

### When Working with This Repository

1. **Always Read Before Modifying**
   - Check existing README structure before editing
   - Review similar datasets for patterns
   - Understand the article context via the provided URLs

2. **Maintain Consistency**
   - Match existing naming conventions in the same dataset
   - Follow the README template used in similar datasets
   - Preserve markdown table formatting

3. **Data Integrity**
   - Never modify CSV data without explicit user request
   - Preserve original data structure and formatting
   - Document any data transformations in README

4. **Documentation Standards**
   - All datasets MUST have a README.md
   - All CSV columns MUST be documented in the data dictionary
   - Always link to the source article

5. **Licensing Awareness**
   - Data is CC-BY 4.0: Attribution required, modifications allowed
   - Code is MIT: Permissive use with attribution
   - Include license information when using/referencing data

### Common Tasks

#### Finding a Dataset
```bash
# Search by topic
grep -r "keyword" */README.md

# Check index for article
grep "article-title" index.csv

# List all datasets
ls -1 | grep -v ".md\|.csv\|.git\|LICENSE"
```

#### Analyzing Dataset Structure
1. Read the README first
2. Check CSV file structure: `head -n 5 dataset-name/data.csv`
3. Count records: `wc -l dataset-name/*.csv`
4. Identify all files: `ls -la dataset-name/`

#### Verifying Data Quality
- Check for required README sections
- Verify all CSV columns are documented
- Ensure article link is valid
- Confirm file references match actual files

#### Creating Data Dictionaries
When documenting CSV columns:
- Use markdown table format
- Column 1: Field name (exactly as in CSV header)
- Column 2: Clear, concise description
- Include data types, units, and valid ranges where relevant
- Note any special values (e.g., "NA", "-1", "NULL")

### Anti-Patterns to Avoid

❌ **Don't**:
- Create new datasets without README documentation
- Modify data without understanding its context
- Use inconsistent naming conventions within a dataset
- Add code without comments or documentation
- Break existing file references in READMEs
- Change README formats arbitrarily

✅ **Do**:
- Maintain existing patterns and conventions
- Document all changes thoroughly
- Test that CSV files are valid (no broken delimiters)
- Preserve backward compatibility when updating
- Link related datasets when relevant

## Data Formats and Standards

### CSV Files
- **Encoding**: UTF-8
- **Delimiter**: Comma (`,`)
- **Header row**: Required (column names)
- **Quoting**: Use quotes for fields containing commas or newlines
- **Line endings**: Unix-style (`\n`) preferred

### README Markdown
- **Heading levels**: Use H1 for title, H2 for sections, H3 for subsections
- **Tables**: Use GitHub-flavored markdown table syntax
- **Links**: Use descriptive text (not bare URLs)
- **Code blocks**: Use triple backticks with language specification

### Code Files
- **Python**: Follow PEP 8 style guidelines
- **R**: Use tidyverse style conventions
- **Notebooks**: Include markdown cells explaining analysis steps
- **Comments**: Document data sources, methodology, assumptions

## Repository Statistics

- **Total datasets**: 100+ individual dataset directories
- **Data formats**: Primarily CSV, some JSON/XML for specific datasets
- **Programming languages**: Python, R, Jupyter notebooks
- **Coverage**: Politics, sports, economics, culture, science

## Live vs. Static Datasets

### Live Datasets
- Indicated by `live=TRUE` in `index.csv`
- Often link to external APIs in README front matter
- May not include static CSV in repository
- Examples: `nfl-elo`, `nba-carmelo`, `trump-approval-ratings`

### Static Datasets
- Historical snapshots from article publication date
- Complete CSV files included in repository
- Not regularly updated (unless article is updated)
- Most datasets fall into this category

## External References

- **Website**: https://data.fivethirtyeight.com/
- **Main Site**: https://fivethirtyeight.com/
- **Contact**: data@fivethirtyeight.com
- **GitHub**: https://github.com/fivethirtyeight/data

## Tips for Efficient Navigation

1. **Start with index.csv**: Find datasets by article or topic
2. **Use grep**: Search README files for keywords
3. **Check timestamps**: Some datasets in dated subdirectories are snapshots
4. **Read READMEs first**: Understand data context before analysis
5. **Follow article links**: Original articles provide crucial context

## Common Questions

**Q: Can I modify these datasets?**
A: Yes, under CC-BY 4.0. Attribution to FiveThirtyEight is required.

**Q: Should I update old datasets with new data?**
A: Only if explicitly requested. Most datasets are historical snapshots.

**Q: What if a README is incomplete?**
A: Improve it following the template, but preserve existing information.

**Q: How do I handle versioned data?**
A: Use date-stamped subdirectories (YYYY_MM_DD format) for multiple versions.

**Q: What if CSV formatting is inconsistent?**
A: Maintain existing format unless fixing a clear error. Document changes.

---

**Last Updated**: 2025-12-29
**Repository Version**: Current as of latest commit
**Maintained by**: FiveThirtyEight Data Team
**For AI Assistants**: This guide prioritizes consistency, documentation quality, and data integrity. When in doubt, follow existing patterns in similar datasets.
