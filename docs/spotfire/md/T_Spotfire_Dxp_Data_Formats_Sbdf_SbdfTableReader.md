# SbdfTableReader Class

| SbdfTableReader Class | Spotfire 15.1 API Reference |
| --- | --- |
This class provides a simple, row-based interface for importing data from the SBDF format.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Data.Formats.SbdfSbdfTableReaderNamespace:[Spotfire.Dxp.Data.Formats.Sbdf](N_Spotfire_Dxp_Data_Formats_Sbdf.md)Assembly:Spotfire.Dxp.Data.Formats.Sbdf (in Spotfire.Dxp.Data.Formats.Sbdf.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [ReadValue](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfTableReader_ReadValue.md) | Returns the next value from the table. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Formats.Sbdf Namespace](N_Spotfire_Dxp_Data_Formats_Sbdf.md)