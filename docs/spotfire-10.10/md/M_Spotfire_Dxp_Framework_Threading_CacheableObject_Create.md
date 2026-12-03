# CacheableObjectCreate Method

| CacheableObjectCreate Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Factory method for creating a cacheable object.Namespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public static CacheableObject Create( Object objectToWrap, int sizeInBytes )
```

##### Parameters
objectToWrapType:SystemObjectThe object to wrap as a cacheable object.sizeInBytesType:SystemInt32The size in bytes.
##### Return Value
Type:[CacheableObject](T_Spotfire_Dxp_Framework_Threading_CacheableObject.md)A cachable object.
## Remarks

---
The caller must guarantee that the object is immutable.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[CacheableObject Class](T_Spotfire_Dxp_Framework_Threading_CacheableObject.md)[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)