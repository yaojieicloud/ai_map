# VirtualColumnProducerVirtualColumnInputIdentifiersCreateIdentifier Method

| VirtualColumnProducerVirtualColumnInputIdentifiersCreateIdentifier Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Use this to create a new[VirtualColumnInputIdentifier](T_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnInputIdentifier.md)Namespace:[Spotfire.Dxp.Data.VirtualColumns](N_Spotfire_Dxp_Data_VirtualColumns.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
protected static VirtualColumnInputIdentifier CreateIdentifier( string identifier )
```

##### Parameters
identifierType:SystemStringAn identifier string unique within the[VirtualColumnProducerVirtualColumnInputIdentifiers](T_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnProducer_VirtualColumnInputIdentifiers.md)implementation.
##### Return Value
Type:[VirtualColumnInputIdentifier](T_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnInputIdentifier.md)The newly created identifier.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Ifidentifieris null |
| ArgumentException | Ifidentifieris the empty string. |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[VirtualColumnProducerVirtualColumnInputIdentifiers Class](T_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnProducer_VirtualColumnInputIdentifiers.md)[Spotfire.Dxp.Data.VirtualColumns Namespace](N_Spotfire_Dxp_Data_VirtualColumns.md)