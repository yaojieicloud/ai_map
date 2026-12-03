# VirtualColumnProducerGetCredentialsModelCore Method

| VirtualColumnProducerGetCredentialsModelCore Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
If the producer has credentials that needs to be filled in by the user, then

            this method should be implemented to return a credentialsmodel that has been 

            registered with an appropriate UI-component in the ViewRegistry. The default

            implementation returns null which means no credentials are necessary.Namespace:[Spotfire.Dxp.Data.VirtualColumns](N_Spotfire_Dxp_Data_VirtualColumns.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[VirtualColumnProducer Class](T_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnProducer.md)[Spotfire.Dxp.Data.VirtualColumns Namespace](N_Spotfire_Dxp_Data_VirtualColumns.md)