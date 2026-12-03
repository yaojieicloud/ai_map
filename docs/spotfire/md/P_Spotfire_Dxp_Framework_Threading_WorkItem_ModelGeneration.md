# WorkItemModelGeneration Property

| WorkItemModelGeneration Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets the associated worker model generation.

            This can be used by the worker to cache information based

            on the worker model state. Should be avoided whenever possible.

            Caching should instead be handled via the caching behavior, 

            the model key and item key functions of

            the worker factory.Namespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public int ModelGeneration { get; }
```

##### Property Value
Type:Int32The worker model generation number.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[WorkItem Class](T_Spotfire_Dxp_Framework_Threading_WorkItem.md)[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)