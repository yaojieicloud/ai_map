# StdfTableReader Class

| StdfTableReader Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
This class provides a simple interface for reading data on the STDF format.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Data.Formats.StdfStdfTableReaderNamespace:[Spotfire.Dxp.Data.Formats.Stdf](N_Spotfire_Dxp_Data_Formats_Stdf.md)Assembly:Spotfire.Dxp.Data.Formats.Stdf (in Spotfire.Dxp.Data.Formats.Stdf.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public sealed class StdfTableReader : IDisposable
```

The StdfTableReader type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [StdfTableReader](M_Spotfire_Dxp_Data_Formats_Stdf_StdfTableReader__ctor.md) | Initializes a new instance of the StdfTableReader class. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [ColumnCount](P_Spotfire_Dxp_Data_Formats_Stdf_StdfTableReader_ColumnCount.md) | Gets the column count. |
|   | [TableMetadata](P_Spotfire_Dxp_Data_Formats_Stdf_StdfTableReader_TableMetadata.md) | Gets the table metadata. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Close](M_Spotfire_Dxp_Data_Formats_Stdf_StdfTableReader_Close.md) | Closes this StdfTableReader instance. Will close the input stream. |
|   | [Dispose](M_Spotfire_Dxp_Data_Formats_Stdf_StdfTableReader_Dispose.md) | Disposes of this StdfTableReader instance. Will close the input stream. |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [ReadLine](M_Spotfire_Dxp_Data_Formats_Stdf_StdfTableReader_ReadLine.md) | Reads the end of line marker on the current row. Must be invoked after ReadValue has been called for all the columns on the row, and before the first value on the next row can be read. |
|   | [ReadValue](M_Spotfire_Dxp_Data_Formats_Stdf_StdfTableReader_ReadValue.md) | Reads and parses the next value from the input. |
|   | [Reset](M_Spotfire_Dxp_Data_Formats_Stdf_StdfTableReader_Reset.md) | Resets the input stream and starts reading from the beginning. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [TryParseFormatHeader](M_Spotfire_Dxp_Data_Formats_Stdf_StdfTableReader_TryParseFormatHeader.md) | Given an input stream, this method tries to parse the first line as an STDF file header. |
|   | [TryParseHeaderLine](M_Spotfire_Dxp_Data_Formats_Stdf_StdfTableReader_TryParseHeaderLine.md) | Given a file path, this method tries to parse the first line of the file as an STDF file header. |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Formats.Stdf Namespace](N_Spotfire_Dxp_Data_Formats_Stdf.md)