# DataRowReaderColumn Class

| DataRowReaderColumn Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Represents a column returned by a[DataRowReader](T_Spotfire_Dxp_Data_DataRowReader.md).
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.DataDataRowReaderColumnNamespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public sealed class DataRowReaderColumn
```

The DataRowReaderColumn type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [DataRowReaderColumn(String, DataType, DataValueCursor)](M_Spotfire_Dxp_Data_DataRowReaderColumn__ctor_1.md) | Create a new column for a DataRowReader with additional properties defined. |
|   | [DataRowReaderColumn(String, DataType, DataColumnProperties, DataValueCursor)](M_Spotfire_Dxp_Data_DataRowReaderColumn__ctor.md) | Create a new column for a DataRowReader. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Cursor](P_Spotfire_Dxp_Data_DataRowReaderColumn_Cursor.md) | Get the cursor that will contains the value in the current row after MoveNext has been called. |
|   | [DataType](P_Spotfire_Dxp_Data_DataRowReaderColumn_DataType.md) | Gets the data type of the column. |
|   | [Name](P_Spotfire_Dxp_Data_DataRowReaderColumn_Name.md) | Gets the name of the column. |
|   | [Properties](P_Spotfire_Dxp_Data_DataRowReaderColumn_Properties.md) | Gets the properties of the column as a read-only collection. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | [GetFormattedCursor](M_Spotfire_Dxp_Data_DataRowReaderColumn_GetFormattedCursor.md) | Get a formatted cursor for retrieving the formatted values from this column. The formatted used is the formatter defined in the properties of this class, if no formatted is defined in the properties then the default formatter for the specified data type is used. The cursor will contain the formatted value in the current row after MoveNext has been called. |
|   | [GetFormattedCursor(IDataFormatter)](M_Spotfire_Dxp_Data_DataRowReaderColumn_GetFormattedCursor_1.md) | Get a formatted cursor for retrieving the formatted values from this column with a specified formatter. The cursor will contain the formatted value in the current row after MoveNext has been called. |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Remarks

---
This class can be used to retrieve properties and the current value. 

            Instances of this class can be retrieved from the[Columns](P_Spotfire_Dxp_Data_DataRowReader_Columns.md)collection.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)