# VirtualValueRendererSettingsSetVirtualColumnProducer Method

| VirtualValueRendererSettingsSetVirtualColumnProducer Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Sets the virtual column producer.Namespace:[Spotfire.Dxp.Application.Visuals.ValueRenderers](N_Spotfire_Dxp_Application_Visuals_ValueRenderers.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public VirtualColumnProducer SetVirtualColumnProducer( TypeIdentifier typeId )
```

##### Parameters
typeIdType:[Spotfire.Dxp.Framework.DocumentModelTypeIdentifier](T_Spotfire_Dxp_Framework_DocumentModel_TypeIdentifier.md)The type id.
##### Return Value
Type:[VirtualColumnProducer](T_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnProducer.md)The virtual column producer associated with the type id.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Thrown iftypeIdnull. |
| ArgumentException | Thrown iftypeIdis not a type identifier for a registered VirtualColumnProducerFactory. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[VirtualValueRendererSettings Class](T_Spotfire_Dxp_Application_Visuals_ValueRenderers_VirtualValueRendererSettings.md)[Spotfire.Dxp.Application.Visuals.ValueRenderers Namespace](N_Spotfire_Dxp_Application_Visuals_ValueRenderers.md)