# SbdfTableReader Constructor (BinaryReader, SbdfTableMetadata, IEnumerableBoolean)

| SbdfTableReader Constructor (BinaryReader, SbdfTableMetadata, IEnumerableBoolean) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Initializes a new instance of the[SbdfTableReader](T_Spotfire_Dxp_Data_Formats_Sbdf_SbdfTableReader.md)class.Namespace:[Spotfire.Dxp.Data.Formats.Sbdf](N_Spotfire_Dxp_Data_Formats_Sbdf.md)Assembly:Spotfire.Dxp.Data.Formats.Sbdf (in Spotfire.Dxp.Data.Formats.Sbdf.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[SbdfTableReader Class](T_Spotfire_Dxp_Data_Formats_Sbdf_SbdfTableReader.md)SbdfTableReader Overload[Spotfire.Dxp.Data.Formats.Sbdf Namespace](N_Spotfire_Dxp_Data_Formats_Sbdf.md)