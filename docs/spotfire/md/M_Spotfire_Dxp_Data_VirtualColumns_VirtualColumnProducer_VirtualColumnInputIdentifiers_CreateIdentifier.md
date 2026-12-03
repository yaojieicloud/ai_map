# VirtualColumnProducerVirtualColumnInputIdentifiersCreateIdentifier Method

| VirtualColumnProducerVirtualColumnInputIdentifiersCreateIdentifier Method | Spotfire 15.1 API Reference |
| --- | --- |
Use this to create a new[VirtualColumnInputIdentifier](T_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnInputIdentifier.md)Namespace:[Spotfire.Dxp.Data.VirtualColumns](N_Spotfire_Dxp_Data_VirtualColumns.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[VirtualColumnProducerVirtualColumnInputIdentifiers Class](T_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnProducer_VirtualColumnInputIdentifiers.md)[Spotfire.Dxp.Data.VirtualColumns Namespace](N_Spotfire_Dxp_Data_VirtualColumns.md)