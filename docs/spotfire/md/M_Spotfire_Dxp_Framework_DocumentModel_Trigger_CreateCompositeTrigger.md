# TriggerCreateCompositeTrigger Method

| TriggerCreateCompositeTrigger Method | Spotfire 15.1 API Reference |
| --- | --- |
Creates a[Trigger](T_Spotfire_Dxp_Framework_DocumentModel_Trigger.md)that fires when any of the specifiedtriggersfire.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public static Trigger CreateCompositeTrigger( params Trigger[] triggers )
```

##### Parameters
triggersType:[Spotfire.Dxp.Framework.DocumentModelTrigger](T_Spotfire_Dxp_Framework_DocumentModel_Trigger.md)The triggers that shall be composed. When one of these triggers fires, 

            the returned composite trigger fires. Triggers that arenullare ignored.
##### Return Value
Type:[Trigger](T_Spotfire_Dxp_Framework_DocumentModel_Trigger.md)
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Trigger Class](T_Spotfire_Dxp_Framework_DocumentModel_Trigger.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)