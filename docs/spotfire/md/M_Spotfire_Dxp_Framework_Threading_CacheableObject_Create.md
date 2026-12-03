# CacheableObjectCreate Method

| CacheableObjectCreate Method | Spotfire 15.1 API Reference |
| --- | --- |
Factory method for creating a cacheable object.Namespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[CacheableObject Class](T_Spotfire_Dxp_Framework_Threading_CacheableObject.md)[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)