# VirtualColumnProducerGetCredentialsModelCore Method

| VirtualColumnProducerGetCredentialsModelCore Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
If the producer has credentials that needs to be filled in by the user, then

            this method should be implemented to return a credentialsmodel that has been 

            registered with an appropriate UI-component in the ViewRegistry. The default

            implementation returns null which means no credentials are necessary.Namespace:[Spotfire.Dxp.Data.VirtualColumns](N_Spotfire_Dxp_Data_VirtualColumns.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[VirtualColumnProducer Class](T_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnProducer.md)[Spotfire.Dxp.Data.VirtualColumns Namespace](N_Spotfire_Dxp_Data_VirtualColumns.md)