# TextDataReaderSettings Class

| TextDataReaderSettings Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Settings for the[TextFileDataSource](T_Spotfire_Dxp_Data_Import_TextFileDataSource.md)class.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Data.ImportTextDataReaderSettingsNamespace:[Spotfire.Dxp.Data.Import](N_Spotfire_Dxp_Data_Import.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(2, 0)] public sealed class TextDataReaderSettings
```

The TextDataReaderSettings type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [TextDataReaderSettings](M_Spotfire_Dxp_Data_Import_TextDataReaderSettings__ctor.md) | Initializes a new instance of the TextDataReaderSettings class. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [AllowNewlinesInQuotedFields](P_Spotfire_Dxp_Data_Import_TextDataReaderSettings_AllowNewlinesInQuotedFields.md) | Gets or sets a value indicating whether the data set has quoted fields which contain newline characters (that is, multi-line fields). |
|   | [CodePage](P_Spotfire_Dxp_Data_Import_TextDataReaderSettings_CodePage.md) | Gets or sets the code page. |
|   | [ColumnNameConcatenation](P_Spotfire_Dxp_Data_Import_TextDataReaderSettings_ColumnNameConcatenation.md) | Gets or sets the format string used to concatenate the column names if there are more than one column name row defined. |
|   | [ColumnNameNullValueReplacement](P_Spotfire_Dxp_Data_Import_TextDataReaderSettings_ColumnNameNullValueReplacement.md) | Gets or sets the way an empty field is replaced if there are more than one name row. |
|   | [ColumnNameNullValueReplacementString](P_Spotfire_Dxp_Data_Import_TextDataReaderSettings_ColumnNameNullValueReplacementString.md) | Gets or sets the string used to replace empty fields when concatenation column names. |
|   | [ColumnNameRows](P_Spotfire_Dxp_Data_Import_TextDataReaderSettings_ColumnNameRows.md) | Gets a readonly collection of column name rows. |
|   | [CommentPrefix](P_Spotfire_Dxp_Data_Import_TextDataReaderSettings_CommentPrefix.md) | Gets or sets the string describing how a commented line starts. |
|   | [ConstantFieldCount](P_Spotfire_Dxp_Data_Import_TextDataReaderSettings_ConstantFieldCount.md) | Gets or sets the number of columns in the data set. |
|   | [CultureName](P_Spotfire_Dxp_Data_Import_TextDataReaderSettings_CultureName.md) | Gets or sets the name of the explicitly set culture. Example: "en-US" for English(United States) culture settings. |
|   | [DataTypesGivenName](P_Spotfire_Dxp_Data_Import_TextDataReaderSettings_DataTypesGivenName.md) | Gets a mapping (Dictionary) between column names and column types. |
|   | [DefaultColumnName](P_Spotfire_Dxp_Data_Import_TextDataReaderSettings_DefaultColumnName.md) | Gets or sets the default column name. Add a "{0}" to get a 1-based index applied to the column name. If no "{0}" is added, one will be automatically appended to the end. |
|   | [HasQuoteChar](P_Spotfire_Dxp_Data_Import_TextDataReaderSettings_HasQuoteChar.md) | Gets or sets a value indicating whether the data set has quote characters. The quote character to use is set in QuoteChar. |
|   | [HasTrailingSeparator](P_Spotfire_Dxp_Data_Import_TextDataReaderSettings_HasTrailingSeparator.md) | Gets or sets a value indicating whether the data has trailing separator. |
|   | [IgnoreColumns](P_Spotfire_Dxp_Data_Import_TextDataReaderSettings_IgnoreColumns.md) | Gets a readonly collection of ignored columns. |
|   | [IgnoreRows](P_Spotfire_Dxp_Data_Import_TextDataReaderSettings_IgnoreRows.md) | Gets a readonly collection of ignored rows. |
|   | [MinimumFieldCount](P_Spotfire_Dxp_Data_Import_TextDataReaderSettings_MinimumFieldCount.md) | Gets or sets the minimum number of columns in the data set. |
|   | [NullValueDescriptor](P_Spotfire_Dxp_Data_Import_TextDataReaderSettings_NullValueDescriptor.md) | Gets or sets the string describing how a null value will be described in the data set. |
|   | [QuoteChar](P_Spotfire_Dxp_Data_Import_TextDataReaderSettings_QuoteChar.md) | Gets or sets the quote character. |
|   | [QuoteCharEscape](P_Spotfire_Dxp_Data_Import_TextDataReaderSettings_QuoteCharEscape.md) | Gets or sets the quote character escape sequence. |
|   | [ReadOnly](P_Spotfire_Dxp_Data_Import_TextDataReaderSettings_ReadOnly.md) | Gets or sets a value indicating whether this instance is readonly. |
|   | [Separator](P_Spotfire_Dxp_Data_Import_TextDataReaderSettings_Separator.md) | Gets or sets the separator string used to split the data set into fields. |
|   | [StartReadingRow](P_Spotfire_Dxp_Data_Import_TextDataReaderSettings_StartReadingRow.md) | Gets or sets the row to start reading from. |
|   | [TypesRow](P_Spotfire_Dxp_Data_Import_TextDataReaderSettings_TypesRow.md) | Gets or sets the types row. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [AddColumnNameRow](M_Spotfire_Dxp_Data_Import_TextDataReaderSettings_AddColumnNameRow.md) | Adds the provided row to the list of column name rows. |
|   | [AddColumnNameRows](M_Spotfire_Dxp_Data_Import_TextDataReaderSettings_AddColumnNameRows.md) | Adds the provided rows to the list of column name rows. |
|   | [AddIgnoreColumn](M_Spotfire_Dxp_Data_Import_TextDataReaderSettings_AddIgnoreColumn.md) | Adds the provided column to the list of ignored columns. |
|   | [AddIgnoreColumns](M_Spotfire_Dxp_Data_Import_TextDataReaderSettings_AddIgnoreColumns.md) | Adds the provided columns to the list of ignore columns. |
|   | [AddIgnoreRow](M_Spotfire_Dxp_Data_Import_TextDataReaderSettings_AddIgnoreRow.md) | Adds the provided row to the list of ignored rows. |
|   | [AddIgnoreRows](M_Spotfire_Dxp_Data_Import_TextDataReaderSettings_AddIgnoreRows.md) | Adds the provided rows to the list of ignored rows. |
|   | [AddPercentColumn](M_Spotfire_Dxp_Data_Import_TextDataReaderSettings_AddPercentColumn.md) | Adds a column to the list of percent columns. |
|   | [ClearColumnNameRows](M_Spotfire_Dxp_Data_Import_TextDataReaderSettings_ClearColumnNameRows.md) | Clears the list of column name rows. |
|   | [ClearColumnNames](M_Spotfire_Dxp_Data_Import_TextDataReaderSettings_ClearColumnNames.md) | Clears the list of column names. If the clearPersisted flag is false, the persisted names are kept. |
|   | [ClearDataTypes](M_Spotfire_Dxp_Data_Import_TextDataReaderSettings_ClearDataTypes.md) | Clears the list of data types. If the clearPersisted flag is false, the persisted data types are kept. |
|   | [ClearFormatters](M_Spotfire_Dxp_Data_Import_TextDataReaderSettings_ClearFormatters.md) | Clears the list of formatters. If the clearPersisted flag is false, the persisted formatters are kept. |
|   | [ClearIgnoreColumns](M_Spotfire_Dxp_Data_Import_TextDataReaderSettings_ClearIgnoreColumns.md) | Clears the list of ignored columns. |
|   | [ClearIgnoreRows](M_Spotfire_Dxp_Data_Import_TextDataReaderSettings_ClearIgnoreRows.md) | Clears the list of ignored rows. |
|   | [ClearParsers](M_Spotfire_Dxp_Data_Import_TextDataReaderSettings_ClearParsers.md) | Clear the list of parsers. |
|   | [ClearPercentColumns](M_Spotfire_Dxp_Data_Import_TextDataReaderSettings_ClearPercentColumns.md) | Clears the list of Percent columns. |
|   | [Clone](M_Spotfire_Dxp_Data_Import_TextDataReaderSettings_Clone.md) | Makes a clone of the settings object. |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | [GetColumnName](M_Spotfire_Dxp_Data_Import_TextDataReaderSettings_GetColumnName.md) | Gets the name for a specific column. |
|   | [GetColumnOffset](M_Spotfire_Dxp_Data_Import_TextDataReaderSettings_GetColumnOffset.md) | Gets the offset for the column, that is the count of ignored columns prior to this column. This is used when reading the data in TextDataReader. |
|   | [GetDataType](M_Spotfire_Dxp_Data_Import_TextDataReaderSettings_GetDataType.md) | Gets the DataType for a specific column. |
|   | [GetDataTypeName](M_Spotfire_Dxp_Data_Import_TextDataReaderSettings_GetDataTypeName.md) | Gets the Spotfire type for the specified column. |
|   | [GetFormatter](M_Spotfire_Dxp_Data_Import_TextDataReaderSettings_GetFormatter.md) | Gets the IDataFormatter for the provided column. |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | [GetInvariantCurrencySymbol](M_Spotfire_Dxp_Data_Import_TextDataReaderSettings_GetInvariantCurrencySymbol.md) | Gets the invariant currency symbol, if one exists. |
|   | [GetParser](M_Spotfire_Dxp_Data_Import_TextDataReaderSettings_GetParser.md) | Gets the parser that will be used to parse this column. If none has been set, None will be returned. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [HasMoreHeaders](M_Spotfire_Dxp_Data_Import_TextDataReaderSettings_HasMoreHeaders.md) | Returns true if there are any type or name rows with higher number than the provided row number. |
|   | [IsPercentColumn](M_Spotfire_Dxp_Data_Import_TextDataReaderSettings_IsPercentColumn.md) | Returns true if the provided column is present in the list of percent columns. |
|   | [RemoveColumnName](M_Spotfire_Dxp_Data_Import_TextDataReaderSettings_RemoveColumnName.md) | Removes the column name from the list of column names. |
|   | [RemoveColumnNameRows](M_Spotfire_Dxp_Data_Import_TextDataReaderSettings_RemoveColumnNameRows.md) | Removes the provided rows from the list of column name rows. |
|   | [RemoveDataType](M_Spotfire_Dxp_Data_Import_TextDataReaderSettings_RemoveDataType.md) | Removes the stored data type for the specified column. |
|   | [RemoveFormatter](M_Spotfire_Dxp_Data_Import_TextDataReaderSettings_RemoveFormatter.md) | Removes the IDataFormatter for the provided column. |
|   | [RemoveIgnoreColumns](M_Spotfire_Dxp_Data_Import_TextDataReaderSettings_RemoveIgnoreColumns.md) | Removes the provided columns to the list of ignored columns. |
|   | [RemoveIgnoreRows](M_Spotfire_Dxp_Data_Import_TextDataReaderSettings_RemoveIgnoreRows.md) | Removes the provided rows from the list of ignored rows. |
|   | [RemoveParser](M_Spotfire_Dxp_Data_Import_TextDataReaderSettings_RemoveParser.md) | Removes the parser for the provided column from the list of parsers, if it exists. |
|   | [RemovePercentColumn](M_Spotfire_Dxp_Data_Import_TextDataReaderSettings_RemovePercentColumn.md) | Removes the provided column from the list of percent columns, if it exists. |
|   | [SetColumnName](M_Spotfire_Dxp_Data_Import_TextDataReaderSettings_SetColumnName.md) | Explicitly sets the name of a column. |
|   | [SetDataType](M_Spotfire_Dxp_Data_Import_TextDataReaderSettings_SetDataType.md) | Explicitly sets the DataType of a column. |
|   | [SetFormatter](M_Spotfire_Dxp_Data_Import_TextDataReaderSettings_SetFormatter.md) | Sets the IDataFormatter for the provided column. |
|   | [SetInvariantCurrencySymbol](M_Spotfire_Dxp_Data_Import_TextDataReaderSettings_SetInvariantCurrencySymbol.md) | Sets the invariant currency symbol for the provided column index. |
|   | [SetParser](M_Spotfire_Dxp_Data_Import_TextDataReaderSettings_SetParser.md) | Sets the parser to use for the provided column. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [ValidateColumnType](M_Spotfire_Dxp_Data_Import_TextDataReaderSettings_ValidateColumnType.md) | Validates the data type string, and if valid return the corresponding data type, otherwise returns Undefined. |
|   | [ValidateUniqueLines](M_Spotfire_Dxp_Data_Import_TextDataReaderSettings_ValidateUniqueLines.md) | A sanity check to make sure that no name rows, type row or ignored rows are the same. |
|   | [VerifyDefaultColumnName(String)](M_Spotfire_Dxp_Data_Import_TextDataReaderSettings_VerifyDefaultColumnName.md) | Verifies if the string is a valid default column name string. |
|   | [VerifyDefaultColumnName(String, String)](M_Spotfire_Dxp_Data_Import_TextDataReaderSettings_VerifyDefaultColumnName_1.md) | Verifies if the string is a valid default column name string. |
Top
## Events

---

|   | Name | Description |
| --- | --- | --- |
|   | [CultureChanged](E_Spotfire_Dxp_Data_Import_TextDataReaderSettings_CultureChanged.md) | Event raised when the culture is changed in the settings object. |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Import Namespace](N_Spotfire_Dxp_Data_Import.md)