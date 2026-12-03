# SbdfTableSliceReadSlices Method (BinaryReader, SbdfTableMetadata, IEnumerableBoolean)

| SbdfTableSliceReadSlices Method (BinaryReader, SbdfTableMetadata, IEnumerableBoolean) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Enumerates over all slices in the stream of the binary reader.Namespace:[Spotfire.Dxp.Data.Formats.Sbdf](N_Spotfire_Dxp_Data_Formats_Sbdf.md)Assembly:Spotfire.Dxp.Data.Formats.Sbdf (in Spotfire.Dxp.Data.Formats.Sbdf.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[SbdfTableSlice Class](T_Spotfire_Dxp_Data_Formats_Sbdf_SbdfTableSlice.md)ReadSlices Overload[Spotfire.Dxp.Data.Formats.Sbdf Namespace](N_Spotfire_Dxp_Data_Formats_Sbdf.md)