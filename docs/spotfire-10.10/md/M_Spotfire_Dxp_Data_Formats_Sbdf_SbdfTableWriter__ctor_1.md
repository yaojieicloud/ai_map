# SbdfTableWriter Constructor (BinaryWriter, SbdfTableMetadata, ActionInt32)

| SbdfTableWriter Constructor (BinaryWriter, SbdfTableMetadata, ActionInt32) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Initializes a new instance of the[SbdfTableWriter](T_Spotfire_Dxp_Data_Formats_Sbdf_SbdfTableWriter.md)class.Namespace:[Spotfire.Dxp.Data.Formats.Sbdf](N_Spotfire_Dxp_Data_Formats_Sbdf.md)Assembly:Spotfire.Dxp.Data.Formats.Sbdf (in Spotfire.Dxp.Data.Formats.Sbdf.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public SbdfTableWriter( BinaryWriter writer, SbdfTableMetadata metadata, Action<int> onProgressAction )
```

##### Parameters
writerType:System.IOBinaryWriterThe output stream. The caller owns the stream and is responsible

            for closing it after the SbdfTableWriter has been disposed (since a file may contain more than

            one table).metadataType:[Spotfire.Dxp.Data.Formats.SbdfSbdfTableMetadata](T_Spotfire_Dxp_Data_Formats_Sbdf_SbdfTableMetadata.md)The table metadata, which must include metadata for all columns.onProgressActionType:SystemActionInt32The method to call for every 1000 written row.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[SbdfTableWriter Class](T_Spotfire_Dxp_Data_Formats_Sbdf_SbdfTableWriter.md)SbdfTableWriter Overload[Spotfire.Dxp.Data.Formats.Sbdf Namespace](N_Spotfire_Dxp_Data_Formats_Sbdf.md)