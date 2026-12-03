# AddInVirtualColumnRegistrarRegisterTColumnProducer, TVirtualWorker Method (CustomTypeIdentifier, LicensedFunction)

| AddInVirtualColumnRegistrarRegisterTColumnProducer, TVirtualWorker Method (CustomTypeIdentifier, LicensedFunction) | Spotfire 15.1 API Reference |
| --- | --- |
Register a virtual column producer.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void Register<TColumnProducer, TVirtualWorker>( CustomTypeIdentifier typeId, LicensedFunction requiredLicense ) where TColumnProducer : new(), CustomVirtualColumnProducer where TVirtualWorker : new(), CustomVirtualValueWorker<TColumnProducer>
```

##### Parameters
typeIdType:[Spotfire.Dxp.Application.ExtensionCustomTypeIdentifier](T_Spotfire_Dxp_Application_Extension_CustomTypeIdentifier.md)The type identifier of the producer to add.requiredLicenseType:[Spotfire.Dxp.Framework.LicenseLicensedFunction](T_Spotfire_Dxp_Framework_License_LicensedFunction.md)The license a user have to have to use the producer.
##### Type Parameters
TColumnProducerThe type of the[CustomVirtualColumnProducer](T_Spotfire_Dxp_Application_Extension_CustomVirtualColumnProducer.md).TVirtualWorkerThe type of the value worker.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[AddInVirtualColumnRegistrar Class](T_Spotfire_Dxp_Application_Extension_AddIn_VirtualColumnRegistrar.md)Register Overload[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)