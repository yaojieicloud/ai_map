# StdfTableWriter Class

| StdfTableWriter Class | Spotfire 15.1 API Reference |
| --- | --- |
This class provides a simple interface for writing data to the STDF format.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Data.Formats.StdfStdfTableWriterNamespace:[Spotfire.Dxp.Data.Formats.Stdf](N_Spotfire_Dxp_Data_Formats_Stdf.md)Assembly:Spotfire.Dxp.Data.Formats.Stdf (in Spotfire.Dxp.Data.Formats.Stdf.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public sealed class StdfTableWriter : IDisposable
```

The StdfTableWriter type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [StdfTableWriter(Stream, StdfTableMetadata)](M_Spotfire_Dxp_Data_Formats_Stdf_StdfTableWriter__ctor.md) | Initializes a new instance of the StdfTableWriter class. |
|   | [StdfTableWriter(Stream, StdfTableMetadata, Encoding, String)](M_Spotfire_Dxp_Data_Formats_Stdf_StdfTableWriter__ctor_1.md) | Initializes a new instance of the StdfTableWriter class. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Close](M_Spotfire_Dxp_Data_Formats_Stdf_StdfTableWriter_Close.md) | Closes this TableWrite instance and the underlying stream. |
|   | [Dispose](M_Spotfire_Dxp_Data_Formats_Stdf_StdfTableWriter_Dispose.md) | Disposes of this StdfTableWriter instance. Will flush and close the output stream. |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | [Flush](M_Spotfire_Dxp_Data_Formats_Stdf_StdfTableWriter_Flush.md) | Flushes all buffered output to the underlying output stream. |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [WriteLine](M_Spotfire_Dxp_Data_Formats_Stdf_StdfTableWriter_WriteLine.md) | Writes the STDF end-of-line character sequence to the output stream. |
|   | [WriteValue](M_Spotfire_Dxp_Data_Formats_Stdf_StdfTableWriter_WriteValue.md) | Adds a value to the table. Values are added in a row-based manner, round-robin. For each row values must be provided for all columns. A null argument is interpreted as a null/missing value. |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Formats.Stdf Namespace](N_Spotfire_Dxp_Data_Formats_Stdf.md)