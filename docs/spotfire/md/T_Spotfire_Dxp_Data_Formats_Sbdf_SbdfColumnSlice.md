# SbdfColumnSlice Class

| SbdfColumnSlice Class | Spotfire 15.1 API Reference |
| --- | --- |
Represents a read-only block of data in a column.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Data.Formats.SbdfSbdfColumnSliceNamespace:[Spotfire.Dxp.Data.Formats.Sbdf](N_Spotfire_Dxp_Data_Formats_Sbdf.md)Assembly:Spotfire.Dxp.Data.Formats.Sbdf (in Spotfire.Dxp.Data.Formats.Sbdf.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public sealed class SbdfColumnSlice
```

The SbdfColumnSlice type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [ErrorCodes](P_Spotfire_Dxp_Data_Formats_Sbdf_SbdfColumnSlice_ErrorCodes.md) | Gets the error codes. Returns a SbdfValueArray of String or null if there are no error codes. |
|   | [InvalidValues](P_Spotfire_Dxp_Data_Formats_Sbdf_SbdfColumnSlice_InvalidValues.md) | Gets the invalid values. Returns a SbdfValueArray of Bool or null if there are no invalid values. |
|   | [ReplacedValues](P_Spotfire_Dxp_Data_Formats_Sbdf_SbdfColumnSlice_ReplacedValues.md) | Gets the replaced values. Returns a SbdfValueArray of Bool or null if there are no replaced values. |
|   | [RowCount](P_Spotfire_Dxp_Data_Formats_Sbdf_SbdfColumnSlice_RowCount.md) | Gets the total number of rows in this SbdfColumnSlice. |
|   | [Values](P_Spotfire_Dxp_Data_Formats_Sbdf_SbdfColumnSlice_Values.md) | Gets the values in this SbdfColumnSlice. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [Read](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfColumnSlice_Read.md) | Reads a column slice from the binary reader. |
|   | [Skip](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfColumnSlice_Skip.md) | Skips over a SbdfColumnSlice section in the reader. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [Write](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfColumnSlice_Write.md) | Writes the contents of this column slice to writer. |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Formats.Sbdf Namespace](N_Spotfire_Dxp_Data_Formats_Sbdf.md)