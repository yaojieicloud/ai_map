# VirtualColumnProducerGetCredentialsModelCore Method

| VirtualColumnProducerGetCredentialsModelCore Method | Spotfire 15.1 API Reference |
| --- | --- |
If the producer has credentials that needs to be filled in by the user, then

            this method should be implemented to return a credentialsmodel that has been 

            registered with an appropriate UI-component in the ViewRegistry. The default

            implementation returns null which means no credentials are necessary.Namespace:[Spotfire.Dxp.Data.VirtualColumns](N_Spotfire_Dxp_Data_VirtualColumns.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
protected virtual CredentialsModel GetCredentialsModelCore()
```

##### Return Value
Type:[CredentialsModel](T_Spotfire_Dxp_Framework_ApplicationModel_CredentialsModel.md)
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[VirtualColumnProducer Class](T_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnProducer.md)[Spotfire.Dxp.Data.VirtualColumns Namespace](N_Spotfire_Dxp_Data_VirtualColumns.md)