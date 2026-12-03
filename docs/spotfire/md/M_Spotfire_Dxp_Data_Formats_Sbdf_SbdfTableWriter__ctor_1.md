# SbdfTableWriter Constructor (BinaryWriter, SbdfTableMetadata, ActionInt32)

| SbdfTableWriter Constructor (BinaryWriter, SbdfTableMetadata, ActionInt32) | Spotfire 15.1 API Reference |
| --- | --- |
Initializes a new instance of the[SbdfTableWriter](T_Spotfire_Dxp_Data_Formats_Sbdf_SbdfTableWriter.md)class.Namespace:[Spotfire.Dxp.Data.Formats.Sbdf](N_Spotfire_Dxp_Data_Formats_Sbdf.md)Assembly:Spotfire.Dxp.Data.Formats.Sbdf (in Spotfire.Dxp.Data.Formats.Sbdf.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[SbdfTableWriter Class](T_Spotfire_Dxp_Data_Formats_Sbdf_SbdfTableWriter.md)SbdfTableWriter Overload[Spotfire.Dxp.Data.Formats.Sbdf Namespace](N_Spotfire_Dxp_Data_Formats_Sbdf.md)