# SbdfTableReader Class

| SbdfTableReader Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
This class provides a simple, row-based interface for importing data from the SBDF format.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Data.Formats.SbdfSbdfTableReaderNamespace:[Spotfire.Dxp.Data.Formats.Sbdf](N_Spotfire_Dxp_Data_Formats_Sbdf.md)Assembly:Spotfire.Dxp.Data.Formats.Sbdf (in Spotfire.Dxp.Data.Formats.Sbdf.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public sealed class SbdfTableReader : IDisposable
```

The SbdfTableReader type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [SbdfTableReader(BinaryReader, SbdfTableMetadata)](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfTableReader__ctor.md) | Initializes a new instance of the SbdfTableReader class. |
|   | [SbdfTableReader(BinaryReader, SbdfTableMetadata, IEnumerableBoolean)](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfTableReader__ctor_1.md) | Initializes a new instance of the SbdfTableReader class. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [ColumnCount](P_Spotfire_Dxp_Data_Formats_Sbdf_SbdfTableReader_ColumnCount.md) | Gets the column count. |
|   | [Columns](P_Spotfire_Dxp_Data_Formats_Sbdf_SbdfTableReader_Columns.md) | Gets the metadata for the columns to read. |
|   | [Values](P_Spotfire_Dxp_Data_Formats_Sbdf_SbdfTableReader_Values.md) | Gets an enumerable over all of the values. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Dispose](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfTableReader_Dispose.md) | Disposes of this TableWriter instance. Will flush and release the internal buffers, but not close the output stream. |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [ReadValue](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfTableReader_ReadValue.md) | Returns the next value from the table. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Formats.Sbdf Namespace](N_Spotfire_Dxp_Data_Formats_Sbdf.md)