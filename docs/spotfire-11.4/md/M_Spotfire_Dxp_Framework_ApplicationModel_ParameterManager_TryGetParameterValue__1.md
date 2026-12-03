# ParameterManagerTryGetParameterValueT Method

| ParameterManagerTryGetParameterValueT Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets the value assigned to the parameter identified by the givenparameterName.Namespace:[Spotfire.Dxp.Framework.ApplicationModel](N_Spotfire_Dxp_Framework_ApplicationModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public abstract bool TryGetParameterValue<T>( string parameterName, out T value )
```

##### Parameters
parameterNameType:SystemStringThe parameter name.valueType:TThe parameter value.
##### Type Parameters
TThe type of the parameter value. The supported types are:string,int,long,decimal,float,double,DateTime,TimeSpanandboolor a generic list (IList`1) of any of these types.
##### Return Value
Type:Booleantrueif the parameter exists and has a value that can be converted to the type given byT;

            otherwise,false.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ParameterManager Class](T_Spotfire_Dxp_Framework_ApplicationModel_ParameterManager.md)[Spotfire.Dxp.Framework.ApplicationModel Namespace](N_Spotfire_Dxp_Framework_ApplicationModel.md)