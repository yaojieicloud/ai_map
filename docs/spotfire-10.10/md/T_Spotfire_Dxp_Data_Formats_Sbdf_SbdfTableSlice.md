# SbdfTableSlice Class

| SbdfTableSlice Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Represents a slice of a data table.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Data.Formats.SbdfSbdfTableSliceNamespace:[Spotfire.Dxp.Data.Formats.Sbdf](N_Spotfire_Dxp_Data_Formats_Sbdf.md)Assembly:Spotfire.Dxp.Data.Formats.Sbdf (in Spotfire.Dxp.Data.Formats.Sbdf.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public sealed class SbdfTableSlice
```

The SbdfTableSlice type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [ColumnDataTypes](P_Spotfire_Dxp_Data_Formats_Sbdf_SbdfTableSlice_ColumnDataTypes.md) | Gets the column data types. |
|   | [ColumnNames](P_Spotfire_Dxp_Data_Formats_Sbdf_SbdfTableSlice_ColumnNames.md) | Gets the column names. |
|   | [Columns](P_Spotfire_Dxp_Data_Formats_Sbdf_SbdfTableSlice_Columns.md) | Gets the column slices of this table slice. |
|   | [Metadata](P_Spotfire_Dxp_Data_Formats_Sbdf_SbdfTableSlice_Metadata.md) | Gets the unfiltered, complete meta data of this table slice. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [ReadSlices(BinaryReader, SbdfTableMetadata)](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfTableSlice_ReadSlices.md) | Enumerates over all slices in the stream of the binary reader. |
|   | [ReadSlices(BinaryReader, SbdfTableMetadata, IEnumerableBoolean)](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfTableSlice_ReadSlices_1.md) | Enumerates over all slices in the stream of the binary reader. |
|   | [SkipSlices](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfTableSlice_SkipSlices.md) | Skips all table slices in the stream of the binary reader. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [Write](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfTableSlice_Write.md) | Writes this table slice to an output binary writer. |
|   | [WriteEndOfTableMarker](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfTableSlice_WriteEndOfTableMarker.md) | Writes the end of table marker to the binary writer. |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Formats.Sbdf Namespace](N_Spotfire_Dxp_Data_Formats_Sbdf.md)