# SbdfTableReader Constructor (BinaryReader, SbdfTableMetadata, IEnumerableBoolean)

| SbdfTableReader Constructor (BinaryReader, SbdfTableMetadata, IEnumerableBoolean) | Spotfire 15.1 API Reference |
| --- | --- |
Initializes a new instance of the[SbdfTableReader](T_Spotfire_Dxp_Data_Formats_Sbdf_SbdfTableReader.md)class.Namespace:[Spotfire.Dxp.Data.Formats.Sbdf](N_Spotfire_Dxp_Data_Formats_Sbdf.md)Assembly:Spotfire.Dxp.Data.Formats.Sbdf (in Spotfire.Dxp.Data.Formats.Sbdf.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public SbdfTableReader( BinaryReader reader, SbdfTableMetadata metadata, IEnumerable<bool> filteredColumns )
```

##### Parameters
readerType:System.IOBinaryReaderThe input stream. The caller owns the stream and is responsible

            for closing it after the SbdfTableReader has been disposed.metadataType:[Spotfire.Dxp.Data.Formats.SbdfSbdfTableMetadata](T_Spotfire_Dxp_Data_Formats_Sbdf_SbdfTableMetadata.md)The table metadata, which must include metadata for all columns.filteredColumnsType:System.Collections.GenericIEnumerableBooleanDetermines which columns to read.
## Remarks

---
Thereaderis read to the end of its underlying stream.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[SbdfTableReader Class](T_Spotfire_Dxp_Data_Formats_Sbdf_SbdfTableReader.md)SbdfTableReader Overload[Spotfire.Dxp.Data.Formats.Sbdf Namespace](N_Spotfire_Dxp_Data_Formats_Sbdf.md)