# AddInVirtualColumnRegistrarRegisterTColumnProducer, TVirtualWorker Method (CustomTypeIdentifier, LicensedFunction)

| AddInVirtualColumnRegistrarRegisterTColumnProducer, TVirtualWorker Method (CustomTypeIdentifier, LicensedFunction) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Register a virtual column producer.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[AddInVirtualColumnRegistrar Class](T_Spotfire_Dxp_Application_Extension_AddIn_VirtualColumnRegistrar.md)Register Overload[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)