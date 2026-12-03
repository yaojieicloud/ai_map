# VirtualValueRendererSettingsSetVirtualColumnProducer Method

| VirtualValueRendererSettingsSetVirtualColumnProducer Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Sets the virtual column producer.Namespace:[Spotfire.Dxp.Application.Visuals.ValueRenderers](N_Spotfire_Dxp_Application_Visuals_ValueRenderers.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[VirtualValueRendererSettings Class](T_Spotfire_Dxp_Application_Visuals_ValueRenderers_VirtualValueRendererSettings.md)[Spotfire.Dxp.Application.Visuals.ValueRenderers Namespace](N_Spotfire_Dxp_Application_Visuals_ValueRenderers.md)