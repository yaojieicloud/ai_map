# SbdfTableSliceReadSlices Method (BinaryReader, SbdfTableMetadata, IEnumerableBoolean)

| SbdfTableSliceReadSlices Method (BinaryReader, SbdfTableMetadata, IEnumerableBoolean) | Spotfire 15.1 API Reference |
| --- | --- |
Enumerates over all slices in the stream of the binary reader.Namespace:[Spotfire.Dxp.Data.Formats.Sbdf](N_Spotfire_Dxp_Data_Formats_Sbdf.md)Assembly:Spotfire.Dxp.Data.Formats.Sbdf (in Spotfire.Dxp.Data.Formats.Sbdf.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public static IEnumerable<SbdfTableSlice> ReadSlices( BinaryReader binaryReader, SbdfTableMetadata tableMetadata, IEnumerable<bool> columnSubset )
```

##### Parameters
binaryReaderType:System.IOBinaryReaderThe binary reader.tableMetadataType:[Spotfire.Dxp.Data.Formats.SbdfSbdfTableMetadata](T_Spotfire_Dxp_Data_Formats_Sbdf_SbdfTableMetadata.md)The table metadata.columnSubsetType:System.Collections.GenericIEnumerableBooleanThe subset of columns to read.
##### Return Value
Type:IEnumerable[SbdfTableSlice](T_Spotfire_Dxp_Data_Formats_Sbdf_SbdfTableSlice.md)An enumeration over all table slices.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[SbdfTableSlice Class](T_Spotfire_Dxp_Data_Formats_Sbdf_SbdfTableSlice.md)ReadSlices Overload[Spotfire.Dxp.Data.Formats.Sbdf Namespace](N_Spotfire_Dxp_Data_Formats_Sbdf.md)