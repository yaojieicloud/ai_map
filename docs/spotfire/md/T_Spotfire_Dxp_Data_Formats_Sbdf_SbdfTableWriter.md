# SbdfTableWriter Class

| SbdfTableWriter Class | Spotfire 15.1 API Reference |
| --- | --- |
This class provides a simple, row-based interface for exporting data to the SBDF format.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Data.Formats.SbdfSbdfTableWriterNamespace:[Spotfire.Dxp.Data.Formats.Sbdf](N_Spotfire_Dxp_Data_Formats_Sbdf.md)Assembly:Spotfire.Dxp.Data.Formats.Sbdf (in Spotfire.Dxp.Data.Formats.Sbdf.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public sealed class SbdfTableWriter : IDisposable
```

The SbdfTableWriter type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [SbdfTableWriter(BinaryWriter, SbdfTableMetadata)](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfTableWriter__ctor.md) | Initializes a new instance of the SbdfTableWriter class. |
|   | [SbdfTableWriter(BinaryWriter, SbdfTableMetadata, ActionInt32)](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfTableWriter__ctor_1.md) | Initializes a new instance of the SbdfTableWriter class. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [AddValue](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfTableWriter_AddValue.md) | Adds a value to the table. Values are added in a row-based manner. For each row values must be provided for all columns. |
|   | [Dispose](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfTableWriter_Dispose.md) | Disposes of this SbdfTableWriter instance. Will flush and release the internal buffers, but not close the output stream. |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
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