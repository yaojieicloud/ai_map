# SbdfTableWriter Constructor (BinaryWriter, SbdfTableMetadata, ActionInt32)

| SbdfTableWriter Constructor (BinaryWriter, SbdfTableMetadata, ActionInt32) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Initializes a new instance of the[SbdfTableWriter](T_Spotfire_Dxp_Data_Formats_Sbdf_SbdfTableWriter.md)class.Namespace:[Spotfire.Dxp.Data.Formats.Sbdf](N_Spotfire_Dxp_Data_Formats_Sbdf.md)Assembly:Spotfire.Dxp.Data.Formats.Sbdf (in Spotfire.Dxp.Data.Formats.Sbdf.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[SbdfTableWriter Class](T_Spotfire_Dxp_Data_Formats_Sbdf_SbdfTableWriter.md)SbdfTableWriter Overload[Spotfire.Dxp.Data.Formats.Sbdf Namespace](N_Spotfire_Dxp_Data_Formats_Sbdf.md)