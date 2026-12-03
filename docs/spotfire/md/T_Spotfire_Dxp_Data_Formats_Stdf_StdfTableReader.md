# StdfTableReader Class

| StdfTableReader Class | Spotfire 15.1 API Reference |
| --- | --- |
This class provides a simple interface for reading data on the STDF format.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Data.Formats.StdfStdfTableReaderNamespace:[Spotfire.Dxp.Data.Formats.Stdf](N_Spotfire_Dxp_Data_Formats_Stdf.md)Assembly:Spotfire.Dxp.Data.Formats.Stdf (in Spotfire.Dxp.Data.Formats.Stdf.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Formats.Stdf Namespace](N_Spotfire_Dxp_Data_Formats_Stdf.md)